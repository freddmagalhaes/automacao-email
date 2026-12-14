"""Trava de segurança do modo de autenticação local.

O AUTH_MODE=local não autentica ninguém: ele simula uma identidade para
testes na máquina do operador. Se o painel for publicado (proxy reverso,
túnel ou porta exposta), qualquer pessoa aprovaria e enviaria e-mail em
nome da conta. Por isso, nesse modo o acesso só é liberado quando o Host
da requisição é local, salvo confirmação explícita do operador.
"""

LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1"}


def host_is_local(host):
    """True se o cabeçalho Host aponta para a própria máquina.

    Host vazio (testes automatizados sem HTTP) é tratado como local:
    requisições reais de navegador sempre trazem o cabeçalho.
    """
    if not host:
        return True
    hostname = host.strip().lower()
    if hostname.startswith("["):
        hostname = hostname[1:].split("]", 1)[0]
    else:
        hostname = hostname.split(":", 1)[0]
    return hostname in LOCAL_HOSTS or hostname.endswith(".localhost")


def local_auth_allowed(host, explicit_confirmation=""):
    """Decide se o AUTH_MODE=local pode atender esta requisição."""
    if host_is_local(host):
        return True
    return explicit_confirmation.strip().lower() == "true"
