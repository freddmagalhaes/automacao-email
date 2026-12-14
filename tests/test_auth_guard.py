"""Trava do AUTH_MODE=local: sem rede, Docker ou credenciais."""

from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "app"))
from auth_guard import host_is_local, local_auth_allowed


class AuthGuard(unittest.TestCase):
    def test_hosts_locais_sao_liberados(self):
        for host in ("localhost:8501", "127.0.0.1:8501", "[::1]:8501", "painel.localhost", ""):
            self.assertTrue(host_is_local(host), host)
            self.assertTrue(local_auth_allowed(host), host)

    def test_host_remoto_e_bloqueado_sem_confirmacao(self):
        for host in ("painel.exemplo.com", "192.168.0.10:8501", "10.0.0.5", "localhost.exemplo.com"):
            self.assertFalse(host_is_local(host), host)
            self.assertFalse(local_auth_allowed(host), host)
            self.assertFalse(local_auth_allowed(host, "false"), host)

    def test_confirmacao_explicita_libera_host_remoto(self):
        self.assertTrue(local_auth_allowed("painel.exemplo.com", "true"))
        self.assertTrue(local_auth_allowed("painel.exemplo.com", " TRUE "))


if __name__ == "__main__":
    unittest.main()
