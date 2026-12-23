"""Writes index.html. The page is static: run this after changing text or skills."""
import html, json, pathlib
H = pathlib.Path(__file__).parent
GH = "https://github.com/ofriimor/"
ROOMS = [  # id, title, line under the picture, links
 ("roof", "El Borot HaMayim", "A Hebrew web app for hiking in Israel, with a trip assistant you can talk to.", [("Open the app", "https://el-borot-hamayim.vercel.app"), ("Code", GH+"el-borot-hamayim")]),
 ("work", "The day job", "Data analyst and data engineer in the Israel Defense Forces since 2024.", [("Read what I built", "#work")]),
 ("piano", "Piano Tutor", "Turns a piano recording into a falling-notes lesson, down to the pedal.", [("Install it", GH+"piano-tutorial-video#install"), ("Code", GH+"piano-tutorial-video")]),
 ("kids", "Kids of the Future", "A TV channel with a real broadcast clock: everyone sees the same moment.", [("Watch", "https://kids-of-the-future-gold.vercel.app"), ("Code", GH+"kids-of-the-future")]),
 ("access", "Access Request Assistant", "From a sentence to verified access, with a manager's approval in the middle.", [("See real runs", GH+"access-request-assistant/tree/HEAD/evidence"), ("Code", GH+"access-request-assistant")]),
 ("tiles", "3D Tiles Security Scanner", "Finds what is dangerous in a 3D package, removes it, and checks again.", [("Run it", GH+"3dtiles-security-scanner#docker"), ("Code", GH+"3dtiles-security-scanner")]),
 ("garage", "Haniti", "Remembers where you left the car, including the floor, zone and spot.", [("Open the app", "https://haniti.vercel.app"), ("Code", GH+"haniti")]),
]
# skill: (family, {room: what it did there})
SKILLS = {
 "LLM integration": ("ai", {"work":"AI inside Tableau and Grafana, so people can simply ask their data.","roof":"Naomi talks in Hebrew; tested code picks the routes she talks about.","access":"The model turns a sentence into fields. Plain rules make the decision.","garage":"An optional smart reader for parking signs that are hard to read."}),
 "LLM APIs": ("ai", {"work":"A proxy that speaks the OpenAI API and forwards to an in-house model.","roof":"Gemini understands the request and phrases the answer.","access":"Gemini reads requests in English or Hebrew.","garage":"Claude reads a sign only when the user turns that on."}),
 "Speech, audio, vision": ("ai", {"piano":"A transcription model finds every note, its length and the pedal.","garage":"Text recognition runs on the phone, so the photo is never uploaded.","roof":"You can speak to Naomi instead of typing."}),
 "Python": ("code", {"work":"Services, gateways and Airflow pipelines.","piano":"The whole tool, from audio to finished video.","kids":"The channel's server, clock and video handling.","access":"The full request flow and its report.","tiles":"The scanner and its 111 checks.","garage":"The server and the engine that decides where you parked."}),
 "SQL": ("data", {"work":"Parameterized queries, data models and performance tuning.","roof":"Tables, migrations and row-level access rules.","garage":"The parking history and garage data model."}),
 "TypeScript": ("code", {"roof":"The entire app.","garage":"The phone web app and its dashboard."}),
 "JavaScript": ("code", {"kids":"The TV set itself, with no framework.","roof":"Scripts that prepare the route data."}),
 "FastAPI": ("back", {"work":"The model proxy and the chat backend.","kids":"Serves the live channel and the library.","tiles":"One endpoint: a package in, a clean one out.","garage":"The API behind the app."}),
 "Flask": ("back", {"work":"Part of the gateway that lets Tableau write data safely."}),
 "Next.js and React": ("back", {"roof":"Installs to the home screen and keeps opened trails offline.","garage":"One-tap parking on any phone."}),
 "Security": ("back", {"work":"Read-only model access and validated input on every query.","access":"Nothing changes before a person approves the exact plan.","tiles":"Stops path tricks, zip bombs and hidden scripts.","roof":"Each person can reach only their own journal."}),
 "Automated tests": ("back", {"roof":"Run on every change.","kids":"194 tests, including the broadcast clock.","access":"36 scenarios, from simple to hostile.","tiles":"80 hand-built packages, checked on every push.","garage":"The same test cases check both the server and the phone engine."}),
 "Airflow": ("data", {"work":"Python workflows that keep recurring data jobs on time."}),
 "dbt": ("data", {"work":"Layered models that give reports clean, reusable tables."}),
 "Kafka": ("data", {"work":"Streams data into the platform as it happens."}),
 "NiFi": ("data", {"work":"Moves data between systems reliably."}),
 "Trino": ("data", {"work":"Queries across sources, and safe writes from Tableau."}),
 "ClickHouse": ("data", {"work":"Fast answers over monitoring data."}),
 "PostgreSQL": ("data", {"work":"Kept healthy in production, around the clock.","roof":"Stores passports, journals and friends.","garage":"Stores parking data, with maps support."}),
 "Elasticsearch": ("data", {"work":"Kept healthy in production, around the clock."}),
 "CockroachDB": ("data", {"work":"Kept healthy in production, around the clock."}),
 "Tableau": ("see", {"work":"I own the platform: server, data sources, access and dashboards."}),
 "Grafana": ("see", {"work":"I own it, and widened what it watches and how fast it warns."}),
 "Prometheus": ("see", {"work":"Metrics and alerts for the production stack."}),
 "Kibana": ("see", {"work":"Search and reports over logs."}),
 "Kubernetes": ("run", {"work":"The on-site environment that hosts the whole stack."}),
 "Docker": ("run", {"work":"How services are packed and shipped.","kids":"Runs the channel in one command.","tiles":"Runs the scanner in one command.","garage":"Packs the server and the dashboard."}),
 "Helm": ("run", {"work":"Describes what runs on Kubernetes."}),
 "ArgoCD": ("run", {"work":"Keeps what runs in step with Git."}),
 "GitHub Actions": ("run", {"roof":"Checks every change before it ships.","tiles":"Runs all the test packages on every push.","garage":"Checks the server, the web app and the phone engine."}),
}
FAM = [  # the order on the page, most relevant first
 ("data", "Data engineering", ["SQL","Airflow","dbt","Kafka","NiFi","Trino","ClickHouse","PostgreSQL","Elasticsearch","CockroachDB"]),
 ("see", "BI and monitoring", ["Tableau","Grafana","Prometheus","Kibana"]),
 ("ai", "AI", ["LLM integration","LLM APIs","Speech, audio, vision"]),
 ("code", "Languages", ["Python","TypeScript","JavaScript"]),
 ("back", "Apps and APIs", ["FastAPI","Flask","Next.js and React","Security","Automated tests"]),
 ("run", "Infrastructure", ["Kubernetes","Docker","Helm","ArgoCD","GitHub Actions"]),
]
assert sorted(sum((f[2] for f in FAM), [])) == sorted(SKILLS)
ROLES = {
 "data": ("Data and BI", ["work","roof","garage"], ["SQL","Python","Airflow","dbt","Kafka","NiFi","Trino","ClickHouse","PostgreSQL","Elasticsearch","CockroachDB","Tableau","Grafana","Prometheus","Kibana"],
   {"work":"Pipelines, a Tableau platform I own end to end, and the monitoring around them.","roof":"403 routes gathered, cleaned and checked before the app may show them.","garage":"Every field says how sure it is. Unknown stays unknown."}),
 "backend": ("Backend", ["work","kids","access","tiles","garage"], ["Python","SQL","FastAPI","Flask","Security","Automated tests","PostgreSQL","Docker","GitHub Actions","LLM APIs","Trino","Kubernetes"],
   {"work":"A model proxy, a chat backend and a secure gateway, all in production.","kids":"A broadcast clock on the server, so every viewer is in sync.","access":"Seven clear steps, and each one can stop the request.","tiles":"Takes untrusted files and returns only what it can prove clean.","garage":"An engine, an API and a database, tested together."}),
 "field": ("Forward deployed", ["work","access","roof","kids"], ["LLM integration","LLM APIs","Python","FastAPI","Tableau","Grafana","Kubernetes","Docker","Security","Next.js and React"],
   {"work":"I sit with the teams, learn what they must decide, then build it and run it.","access":"Shaped around the daily pain of the people who ask and the people who approve.","roof":"From an idea to an app people install.","kids":"Working software in people's hands."}),
}
WORK = [
 ("AI inside Tableau", "Tableau did not support our in-house model. I wrote a proxy that speaks the OpenAI API and routes each request to it, so Tableau's own AI features work and nothing changed for its users.", "Tableau, Python, FastAPI, OpenAI API"),
 ("AI inside Grafana", "People ask in their own words and get an answer from live monitoring data. The model gets controlled, read-only access.", "Grafana, FastAPI, ClickHouse, Trino"),
 ("Dashboards leaders decide with", "I own the Tableau platform end to end, and build the dashboards that bring many teams and systems into one real-time picture.", "Tableau, SQL, Trino"),
 ("Monitoring that sees more, sooner", "I own Grafana and widened what it covers, with new dashboards and alerts, and help keep the production databases running around the clock.", "Grafana, Prometheus, Kubernetes"),
 ("Pipelines that arrive on time", "Data streams in, gets modeled in layers, and reaches reports and monitoring as clean tables.", "Kafka, NiFi, Airflow, dbt"),
 ("One safe place to enter feedback", "Several separate HR feedback systems became a single entry point inside Tableau. The gateway validates everything before it is written.", "Flask, FastAPI, Trino, SQL"),
]
e = html.escape
def link(t, u, i): return f'<a href="{u}"{"" if u[0]=="#" else " rel=noopener"}{" class=go" if i==0 else ""}>{e(t)}</a>'
def room(r):
    i, t, d, ls = r
    img = f'<img src="img/{i}.svg" alt="{e(t)}" width="1000" height="{400 if i=="roof" else 330}">'
    if i == "roof": img = f'<picture><source media="(prefers-color-scheme:dark)" srcset="img/roof-dark.svg">{img}</picture>'
    return f'<section class="floor" id="r-{i}"><a class="pic" href="{ls[0][1]}" tabindex="-1" aria-hidden="true">{img}</a><div class="slab"><h2>{e(t)}</h2><p>{e(d)}</p><div class="ls">{"".join(link(a,b,n) for n,(a,b) in enumerate(ls))}<button type="button" data-room="{i}">Skills used</button></div></div></section>'
def brick(s):
    f, m = SKILLS[s]
    return f'<button type="button" class="b {f}" data-skill="{e(s)}" aria-pressed="false" aria-label="{e(s)}, used in {len(m)} {"room" if len(m)==1 else "rooms"}"><i aria-hidden="true">{"<u></u>"*len(m)}</i>{e(s)}</button>'
fams = "".join(f'<div class="fam"><h3>{n}</h3><div class="bs">{"".join(brick(s) for s in ss)}</div></div>' for f, n, ss in FAM)
data = {"rooms": {r[0]: [r[1], r[2]] for r in ROOMS}, "skills": {k: v[1] for k, v in SKILLS.items()}, "roles": ROLES}
t = (H/"template.html").read_text()
for k, v in {"NAME": (H/"img/name.svg").read_text(), "ROLES": "".join(f'<button type="button" data-role="{k}" aria-pressed="false">{v[0]}</button>' for k, v in ROLES.items()),
  "FAMS": fams, "ROOMS": "".join(map(room, ROOMS)), "WORK": "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p><p class=t>{e(c)}</p></li>" for a, b, c in WORK),
  "DATA": json.dumps(data).replace("</", "<\\/")}.items(): t = t.replace("{{"+k+"}}", v)
(H/"index.html").write_text(t)
