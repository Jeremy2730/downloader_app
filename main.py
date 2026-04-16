from core.orchestrator import ejecutar_descarga

while True:
    try:
        print("\n1) Descargar video")
        print("2) Descargar audio")
        print("3) Convertir resolución")
        print("4) Unir video + audio")
        print("ENTER para salir")

        opcion = input("Elige opción: ").strip()

        if opcion == "":
            print("👋 Saliendo...")
            break

        if opcion not in ["1", "2"]:
            print("❌ Opción inválida")
            continue

        url = input("Pega el link: ").strip()

        # 🔥 validación correcta (DESPUÉS de pedir url)
        if not url or not url.startswith("http"):
            print("⚠️ Debes pegar un link válido\n")
            continue

        if opcion == "1":
            ejecutar_descarga(url, modo="video")
        elif opcion == "2":
            ejecutar_descarga(url, modo="audio")

    except KeyboardInterrupt:
        print("\n👋 Interrumpido")
        break