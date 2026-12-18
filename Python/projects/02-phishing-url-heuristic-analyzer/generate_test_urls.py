import csv
import random
from pathlib import Path

SAFE_HOSTS = [
    "docs.python.org",
    "github.com",
    "www.oracle.com",
    "developer.mozilla.org",
    "cloud.google.com",
    "www.wikipedia.org",
    "learn.microsoft.com",
    "aws.amazon.com",
]

SAFE_PATHS = [
    "/3/library/urllib.parse.html",
    "/lucasgm94",
    "/database/technologies/appdev/apex.html",
    "/en-US/docs/Web/HTTP",
    "/docs",
    "/wiki/Main_Page",
    "/en-us/python/",
    "/getting-started/",
]

MEDIUM_HOSTS = [
    "portal.updates-info.com",
    "login.helpdesk-support.example.org",
    "files.shared-doc-view.net",
    "billing.service-center.example.net",
    "auth.member-portal.example.com",
    "status.cloud-check.example.org",
]

MEDIUM_PATHS = [
    "/account/status",
    "/signin",
    "/verify?doc=88412",
    "/update-payment",
    "/session/check",
    "/profile/security",
]

HIGH_DOMAINS = [
    "secure-bank-auth.xyz",
    "user-check.top",
    "bank-alert.click",
    "account-guard.tk",
    "auth-center.zip",
    "verify-session.ru",
]

HIGH_SUBDOMAINS = [
    "auth.security.verify.account",
    "login.secure.update.billing",
    "confirm.signin.bank.portal",
    "validate.password.account.check",
]

HIGH_PATHS = [
    "/login@secure-auth",
    "/password/reset?session=998877665544332211",
    "/confirm/billing/update-account-now",
    "/verify/account?token=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.extra_long_query_param",
    "/signin?redirect=https://example.org/home",
]

PRIVATE_IPS = [
    "192.168.10.45",
    "10.0.0.23",
    "172.16.5.9",
    "192.168.1.100",
    "10.10.20.30",
]

EDGE_URLS = [
    "https://sub.domain.example.com/articles/how-to-verify-your-account-settings-safely",
    "http://example.com/news/2026/update",
    "https://www.very-long-legitimate-blog-domain-name.example.com/" + ("a" * 60),
    "http://172.16.5.9/health",
]


def _build_low_url(rng: random.Random) -> str:
    host = rng.choice(SAFE_HOSTS)
    path = rng.choice(SAFE_PATHS)
    suffix = f"?ref=lab_{rng.randint(1, 50)}" if rng.random() < 0.35 else ""
    return f"https://{host}{path}{suffix}"


def _build_medium_url(rng: random.Random) -> str:
    scheme = rng.choice(["http", "https"])
    host = rng.choice(MEDIUM_HOSTS)
    path = rng.choice(MEDIUM_PATHS)
    return f"{scheme}://{host}{path}"


def _build_high_url(rng: random.Random) -> str:
    variant = rng.choice(["ip_login", "deep_subdomain", "at_symbol", "long_suspicious"])
    if variant == "ip_login":
        ip = rng.choice(PRIVATE_IPS)
        domain = rng.choice(HIGH_DOMAINS)
        return f"http://{ip}/login@{domain}/verify?id={rng.randint(10000, 99999)}"
    if variant == "deep_subdomain":
        sub = rng.choice(HIGH_SUBDOMAINS)
        domain = rng.choice(HIGH_DOMAINS)
        path = rng.choice(HIGH_PATHS)
        return f"http://{sub}.{domain}{path}"
    if variant == "at_symbol":
        domain = rng.choice(HIGH_DOMAINS)
        return f"http://update-credentials.{domain}/login?user=test@example.com&ref={rng.randint(100, 999)}"
    # long_suspicious
    sub = rng.choice(HIGH_SUBDOMAINS)
    domain = rng.choice(HIGH_DOMAINS)
    extra = "x" * rng.randint(25, 55)
    return f"http://{sub}.{domain}/verify/account/password/update?session={extra}"


def generate_urls(profile: str = "balanced", count: int = 100, seed: int = 42) -> list[dict]:
    rng = random.Random(seed)
    profile = profile.lower()

    generators_by_profile = {
        "balanced": [
            ("low", lambda: _build_low_url(rng)),
            ("medium", lambda: _build_medium_url(rng)),
            ("high", lambda: _build_high_url(rng)),
            ("edge", lambda: rng.choice(EDGE_URLS)),
        ],
        "high_risk_heavy": [
            ("high", lambda: _build_high_url(rng)),
            ("high", lambda: _build_high_url(rng)),
            ("high", lambda: _build_high_url(rng)),
            ("medium", lambda: _build_medium_url(rng)),
            ("low", lambda: _build_low_url(rng)),
        ],
        "legitimate_heavy": [
            ("low", lambda: _build_low_url(rng)),
            ("low", lambda: _build_low_url(rng)),
            ("low", lambda: _build_low_url(rng)),
            ("medium", lambda: _build_medium_url(rng)),
            ("high", lambda: _build_high_url(rng)),
        ],
        "edge_cases": [
            ("edge", lambda: rng.choice(EDGE_URLS)),
            ("edge", lambda: rng.choice(EDGE_URLS)),
            ("medium", lambda: _build_medium_url(rng)),
            ("low", lambda: _build_low_url(rng)),
        ],
    }

    weighted_builders = generators_by_profile.get(profile, generators_by_profile["balanced"])

    rows = []
    for i in range(count):
        category, builder = rng.choice(weighted_builders)
        rows.append({
            "id": i + 1,
            "category_hint": category,
            "url": builder(),
        })
    return rows


def save_to_csv(rows: list[dict], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "category_hint", "url"])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    # Perfiles disponibles: "balanced", "high_risk_heavy", "legitimate_heavy", "edge_cases"
    chosen_profile = "balanced"
    total_urls = 100

    dataset = generate_urls(profile=chosen_profile, count=total_urls, seed=42)

    for item in dataset[:10]:  # Muestra los primeros 10 en consola para no saturar
        print(f"{item['id']:03d} [{item['category_hint']}] -> {item['url']}")

    out_file = Path(__file__).resolve().parent / "sample_urls.csv"
    save_to_csv(dataset, out_file)
    print(f"\nSe generaron {len(dataset)} URLs en: {out_file}")