import socket
import sys
import time

def mostrar_barra_progreso(actual, total, longitud=40):
    porcentaje = actual / total
    completado = int(longitud * porcentaje)
    barra = "█" * completado + "-" * (longitud - completado)
    print(f"\rProgreso: |{barra}| {porcentaje*100:6.2f}% ({actual}/{total})", end="")

def escanear_puertos(ip_objetivo, puerto_inicio, puerto_fin, timeout=1):
    total_puertos = puerto_fin - puerto_inicio + 1
    puertos_abiertos = []

    print(f"\nEscaneando {ip_objetivo} de puerto {puerto_inicio} a {puerto_fin}...\n")
    inicio_tiempo = time.time()

    for indice, puerto in enumerate(range(puerto_inicio, puerto_fin + 1), start=1):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(timeout)
                resultado = s.connect_ex((ip_objetivo, puerto))

                if resultado == 0:
                    puertos_abiertos.append(puerto)
                    print(f"\n[+] Puerto {puerto}: ABIERTO")

                    try:
                        banner = s.recv(1024)
                        banner_texto = banner.decode("utf-8", errors="ignore").strip()

                        if banner_texto:
                            print(f"    Banner: {banner_texto}")
                        else:
                            print("    Banner: No disponible")

                    except socket.timeout:
                        print("    Banner: Tiempo de espera agotado")
                    except:
                        print("    Banner: No disponible")

        except KeyboardInterrupt:
            print("\nEscaneo interrumpido por el usuario.")
            sys.exit()

        mostrar_barra_progreso(indice, total_puertos)

    fin_tiempo = time.time()
    duracion = round(fin_tiempo - inicio_tiempo, 2)

    print("\n\n" + "-" * 60)
    print("Escaneo completado")
    print(f"Puertos abiertos encontrados: {len(puertos_abiertos)}")
    print(f"Tiempo total: {duracion} segundos")
    print("-" * 60)


if __name__ == "__main__":

    ip_objetivo = "189.192.91.211"
    puerto_inicio = 1
    puerto_fin = 2000

    if len(sys.argv) > 1:
        ip_objetivo = sys.argv[1]

    escanear_puertos(ip_objetivo, puerto_inicio, puerto_fin)
