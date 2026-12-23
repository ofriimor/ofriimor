"""Writes index.html. Change the words here, then run this file."""
import html, pathlib
H = pathlib.Path(__file__).parent
GH = "https://github.com/ofriimor/"
STEPS = [  # picture, title, one sentence, skills, picture size
 ("in", "I bring the data in", "It arrives from everywhere, messy. My pipelines put it in order.", ["SQL", "Kafka", "Airflow", "dbt", "NiFi", "Trino"], "600 410"),
 ("see", "I turn it into a picture", "Dashboards that show people what is going on, so they can decide.", ["Tableau", "Grafana", "Prometheus"], "600 400"),
 ("ask", "I let people just ask it", "I added AI to Tableau and Grafana. You ask in your own words and get an answer.", ["Python", "LLMs", "FastAPI"], "610 410"),
 ("run", "And I keep it running", "Day and night. When something breaks, I'm one of the people who fix it.", ["Kubernetes", "Docker", "PostgreSQL", "ClickHouse"], "600 400"),
]
APPS = [  # picture, name, one line, button, link, logo
 ("roof", "El Borot HaMayim", "A hiking passport for Israel", "Open the app", "https://el-borot-hamayim.vercel.app", None),
 ("piano", "Piano Tutor", "A recording in, a lesson out", "See it on GitHub", GH+"piano-tutorial-video", None),
 ("kids", "Kids of the Future", "A TV channel that never stops", "Watch", "https://kids-of-the-future-gold.vercel.app", None),
 ("access", "Access Request Assistant", "AI reads, a person approves", "See it on GitHub", GH+"access-request-assistant", "330 90"),
 ("tiles", "3D Tiles Security Scanner", "Finds the bad block", "See it on GitHub", GH+"3dtiles-security-scanner", None),
 ("garage", "Haniti", "Remembers where you parked", "Open the app", "https://haniti.vercel.app", None),
]
e = html.escape
def step(s):
    i, t, d, sk, (w, h) = *s[:4], s[4].split()
    return f'<section class="step {'pipe' if i == 'in' else i}"><div class="in"><img src="img/{i}.svg" alt="" width="{w}" height="{h}"><div><h2>{e(t)}</h2><p>{e(d)}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in sk)}</ul></div></div></section>'
def app(a):
    i, t, d, b, u, logo = a
    extra = '<img class="mark" src="img/logo-kids.svg" alt="">' if i == "kids" else ""
    head = f'<img class="logo" src="img/logo-{i}.svg" alt="{e(t)}">' if logo else e(t)
    return f'<a class="app {i}" href="{u}"><h3>{head}</h3><p>{e(d)}</p><img src="img/p-{i}.svg" alt="" width="500" height="302">{extra}<span>{e(b)}</span></a>'
t = (H/"template.html").read_text()
for k, v in {"NAME": (H/"img/name.svg").read_text(), "STEPS": "".join(map(step, STEPS)), "APPS": "".join(map(app, APPS))}.items():
    t = t.replace("{{"+k+"}}", v)
(H/"index.html").write_text(t)
