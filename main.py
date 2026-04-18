from core.orchestrator import ejecutar_descarga

while True:
    try:
        print("\n1) Descargar video")
        print("2) Descargar audio")
        print("3) Separar audio y video (archivo local)")
        print("4) Convertir resolución")
        print("5) Unir video + audio\n")
        print("ENTER para salir")

        opcion = input("Elige opción: ").strip()

        if opcion == "":
            print("👋 Saliendo...")
            break

        # 🎧 VIDEO
        if opcion == "1":
            url = input("Pega el link: ").strip()

            if not url.startswith("http"):
                print("⚠️ Link inválido")
                continue

            ejecutar_descarga(url, modo="video")

        # 🎧 AUDIO
        elif opcion == "2":
            url = input("Pega el link: ").strip()

            if not url.startswith("http"):
                print("⚠️ Link inválido")
                continue

            ejecutar_descarga(url, modo="audio")

        # 🔥 SEPARAR
        elif opcion == "3":
            ejecutar_descarga("", modo="separar")

        # 🎬 CONVERTIR
        elif opcion == "4":
            ejecutar_descarga("", modo="convertir")

        # 🔗 UNIR
        elif opcion == "5":
            ejecutar_descarga("", modo="unir")

        else:
            print("❌ Opción inválida")

    except KeyboardInterrupt:
        print("\n👋 Interrumpido")
        break