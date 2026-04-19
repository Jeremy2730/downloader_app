from core.orchestrator import ejecutar_descarga

while True:
    try:
        print("\n1) Descargar video")
        print("2) Descargar audio")
        print("3) Descargar video y audio por separado")
        print("4) Separar audio y video (archivo local)")
        print("5) Unir video + audio")
        print("6) Convertir resolución\n")
        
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


        # descargar video y audio por separado (modo PRO)
        elif opcion == "3":
            url = input("Pega el link: ").strip()

            if not url.startswith("http"):
                print("⚠️ Link inválido")
                continue

            ejecutar_descarga(url, modo="descargar_separado")


        # 🔥 SEPARAR
        elif opcion == "4":
            ejecutar_descarga("", modo="separar")


        # 🔗 UNIR
        elif opcion == "5":
            ejecutar_descarga("", modo="unir")


        # 🎬 CONVERTIR
        elif opcion == "6":
            ejecutar_descarga("", modo="convertir")


        else:
            print("❌ Opción inválida")

    except KeyboardInterrupt:
        print("\n👋 Interrumpido")
        break