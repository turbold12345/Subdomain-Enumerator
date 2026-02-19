from concurrent.futures import ThreadPoolExecutor
from .wordlist import load_wordlist
from .resolver import resolve_subdomain


class SubdomainEnumerator:

    def __init__(self, domain, wordlist_path=None):
        self.domain = domain
        self.wordlist = load_wordlist(wordlist_path)
        self.found = []

    def run(self):
        print(f"Starting subdomain enumeration on {self.domain}\n")

        with ThreadPoolExecutor(max_workers=20) as executor:
            for word in self.wordlist:
                sub = f"{word}.{self.domain}"
                executor.submit(self._check, sub)

    def _check(self, subdomain):
        ip = resolve_subdomain(subdomain)
        if ip:
            print(f"[+] Found: {subdomain} -> {ip}")
            self.found.append((subdomain, ip))

    def save(self, filename):
        with open(filename, "w") as f:
            for sub, ip in self.found:
                f.write(f"{sub} -> {ip}\n")

        print(f"\nResults saved to {filename}")
