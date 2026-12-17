#!/usr/bin/env python3
"""Set the rights a person needs to build templates with an assistant in a project: plan, apply, verify.

  scripts/project-rights.py plan   --group "Developers" [--admin-group "ProjectAdmins"] [FILE]
  scripts/project-rights.py apply  --group ... --yes
  scripts/project-rights.py verify --group ...

An export made without permissions (the examples here, fs-cli --permissionMode NONE) imports as a project in which
the groups have no rights on the stores; the first write over REST then answers 403, the first global content page
in particular. This script gives ONE group what the guides need (editor rights on Page, Site, Media and Content,
full rights on the Template Store and the Global Store, the release workflow where the project has one) and the
admin group everything. `--reader` gives the group see and read only (a base project that must stay as it is).
`--no-workflows` leaves the workflow permissions alone (a project without the BasicWorkflows release workflow).

The work is done by the permissions tool of the firstspirit-configuration skill (plan, apply with read-back, verify),
found where scripts/check-skills.py finds the skills. The policy is scripts/project-rights.policy.json with the group
names filled in. The connection comes from the connection file (scripts/check-connection.py says which one), never
from the command line; the project is the one in FS_PROJECT_ID, and its name is read from the server first and
printed, so you can confirm it. Nothing is guessed: a group that does not exist in the project is reported, not created.
Exit 1 when the tool reports errors or (verify) a difference.
"""
import argparse, importlib.util, json, os, pathlib, subprocess, sys, tempfile, urllib.parse, urllib.request, base64

HERE = pathlib.Path(__file__).resolve().parent
POLICY = HERE / "project-rights.policy.json"


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), HERE / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def split_base_url(url):
    """'https://host[:port]/rest/v1' -> (scheme, host, port). The tool wants them apart."""
    u = urllib.parse.urlsplit(url.strip())
    if u.scheme not in ("http", "https") or not u.hostname:
        raise SystemExit(f"FS_REST_BASE_URL must be http(s)://host[:port]/rest/v1, not {url!r}")
    port = u.port or (443 if u.scheme == "https" else 80)
    return u.scheme, u.hostname, str(port)


def render_policy(group, admin_group, reader=False, workflows=True):
    """The policy with the group names filled in; reader mode narrows the developer role, workflows can be dropped."""
    pol = json.loads(POLICY.read_text(encoding="utf-8"))
    pol["groups"] = {"developer": [group]}
    if admin_group: pol["groups"]["projectAdmin"] = [admin_group]
    else:
        pol["permissions"].pop("projectAdmin", None)
        for w in pol.get("workflows", []): w["roles"] = [r for r in w["roles"] if r != "projectAdmin"]
    if reader:
        pol["permissions"]["developer"] = pol["profiles"]["reader"]["permissions"]["developer"]
        pol["workflows"] = []
    if not workflows: pol["workflows"] = []
    pol.pop("profiles", None); pol.pop("_comment", None)
    for name in [group, admin_group]:
        if name and any(name.lower() == p.lower().rstrip("*") or (p.endswith("*") and name.lower().startswith(p[:-1].lower()))
                        for p in pol["protectedGroups"]):
            raise SystemExit(f"{name} is a protected group; give the rights to the project's own group instead")
    return pol


def find_tool():
    cs = load("check-skills")
    for s in cs.find_skills(cs.search_path()):
        if s["name"] == "firstspirit-configuration":
            tool = pathlib.Path(s["dir"]) / "scripts" / "permissions" / "permissions.py"
            if tool.exists(): return tool
    raise SystemExit("the firstspirit-configuration skill (with scripts/permissions/permissions.py) is not installed; "
                     "install the FirstSpirit AI Toolkit or set FS_SKILLS_PATH (scripts/check-skills.py shows what is found)")


def project_name(base_url, pid, user, password):
    req = urllib.request.Request(f"{base_url.rstrip('/')}/projects/{pid}", headers={
        "Authorization": "Basic " + base64.b64encode(f"{user}:{password}".encode()).decode()})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: return json.load(r).get("name")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"GET /projects/{pid} answered {e.code} (401 login, 403 permission, 404 wrong project ID)")
    except urllib.error.URLError as e:
        raise SystemExit(f"cannot reach {base_url}: {e.reason}")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", choices=["plan", "apply", "verify"])
    ap.add_argument("--group", required=True, help="the group that builds (its name in the project)")
    ap.add_argument("--admin-group", help="the project's administrator group; left alone when not given")
    ap.add_argument("--reader", action="store_true", help="see and read only for --group (a base project that must stay as it is)")
    ap.add_argument("--no-workflows", action="store_true", help="leave the workflow permissions alone")
    ap.add_argument("--yes", action="store_true", help="apply without asking (apply needs it)")
    ap.add_argument("file", nargs="?", help="the connection file (default: scripts/check-connection.py's choice)")
    a = ap.parse_intermixed_args(argv)
    if a.command == "apply" and not a.yes: raise SystemExit("apply changes the project: run plan first, then apply --yes")

    cc = load("check-connection")
    path, _ = cc.locate(a.file)
    values, _ = cc.read_file(path)
    problem = cc.resolve_password(values)
    if problem: raise SystemExit(problem)
    for k in ("FS_REST_BASE_URL", "FS_PROJECT_ID", "FS_USERNAME", "FS_PASSWORD", "FS_STAGE"):
        if not values.get(k): raise SystemExit(f"{k} is empty in the connection file; scripts/check-connection.py explains")
    if values["FS_STAGE"] != "development": raise SystemExit("FS_STAGE is not 'development'; this script works on development projects only")
    scheme, host, port = split_base_url(values["FS_REST_BASE_URL"])
    name = project_name(values["FS_REST_BASE_URL"], values["FS_PROJECT_ID"], values["FS_USERNAME"], values["FS_PASSWORD"])
    print(f"project {values['FS_PROJECT_ID']} is {name!r} on {host}; rights for {a.group!r}"
          + (f", admin {a.admin_group!r}" if a.admin_group else "") + (" (reader)" if a.reader else ""))
    tool = find_tool()
    pol = render_policy(a.group, a.admin_group, a.reader, not a.no_workflows)
    env = {**os.environ, "FS_SCHEME": scheme, "FS_HOST": host, "FS_PORT": port, "FS_PROJECT": name,
           "FS_USERNAME": values["FS_USERNAME"], "FS_PASSWORD": values["FS_PASSWORD"]}  # secret-scan: ignore (read from the file, passed in the environment)
    with tempfile.TemporaryDirectory() as d:
        pf = pathlib.Path(d) / "policy.json"
        pf.write_text(json.dumps(pol, indent=2), encoding="utf-8")
        cmd = [sys.executable, str(tool), a.command, "--policy", str(pf)] + (["--yes"] if a.command == "apply" else [])
        return subprocess.call(cmd, env=env)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
