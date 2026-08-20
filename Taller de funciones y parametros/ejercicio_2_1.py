def conectar_api(url, timeout=30, retries=3, use_ssl=True):
    protocolo = "https" if use_ssl else "http"
    return (f"CONNECT [{protocolo}] -> {url} "
            f"(timeout={timeout}s, retries={retries})")


if __name__ == "__main__":

    print(conectar_api("api.solvitech.co/v1/status"))

    print(conectar_api("api.solvitech.co/v1/status", timeout=10, use_ssl=False))

    print(conectar_api("api.solvitech.co/v1/status", timeout=5, retries=1, use_ssl=True))
