import json
import os
import time
import urllib.parse
import urllib.request

ZAP_URL = "http://172.17.0.1:8090"
TARGET = "http://172.17.0.1:5000/hello?name=TEST"
REPORT = "reports/zap/zap-report.html"


def zap_request(endpoint, params=None):
    query = urllib.parse.urlencode(params or {})
    url = f"{ZAP_URL}{endpoint}"
    if query:
        url += f"?{query}"

    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read()


def wait_scan(endpoint, scan_id):
    while True:
        result = json.loads(
            zap_request(endpoint, {"scanId": scan_id})
        )
        progress = int(result["status"])
        print(f"Progreso del escaneo: {progress}%")

        if progress >= 100:
            break

        time.sleep(5)


def main():
    os.makedirs(os.path.dirname(REPORT), exist_ok=True)

    print("Iniciando Spider de OWASP ZAP...")
    result = json.loads(zap_request(
        "/JSON/spider/action/scan/",
        {"url": TARGET, "maxChildren": 10}
    ))
    wait_scan("/JSON/spider/view/status/", result["scan"])

    print("Iniciando analisis activo...")
    result = json.loads(zap_request(
        "/JSON/ascan/action/scan/",
        {"url": TARGET, "recurse": "true", "inScopeOnly": "false"}
    ))
    wait_scan("/JSON/ascan/view/status/", result["scan"])

    print("Esperando el analisis pasivo...")
    while True:
        result = json.loads(
            zap_request("/JSON/pscan/view/recordsToScan/")
        )
        remaining = int(result["recordsToScan"])
        print(f"Registros pendientes: {remaining}")

        if remaining == 0:
            break

        time.sleep(5)

    print("Generando informe HTML...")
    report = zap_request("/OTHER/core/other/htmlreport/")

    with open(REPORT, "wb") as file:
        file.write(report)

    print(f"Informe generado: {REPORT}")


if __name__ == "__main__":
    main()
