from importlib import import_module


MenuOption = tuple[str, str, bool]


# Menu central: lo que escriba el usuario apunta a un caso de uso.
MENU_OPTIONS: dict[str, MenuOption] = {
    "1": ("Probar conexion con PokeAPI", "src.use_case.uc_01_test_connection", True),
    "2": ("Obtener detalle de un Pokemon", "src.use_case.uc_02_get_pokemon_detail", True),
    "3": ("Listar pagina de Pokemon", "src.use_case.uc_03_list_pokemon_page", False),
    "4": ("Validar datos faltantes", "src.use_case.uc_04_validate_missing_data", False),
    "5": ("Exportar resumen de Pokemon", "src.use_case.uc_05_export_pokemon_summary", False),
    "6": ("Construir plan de cambios", "src.use_case.uc_06_build_change_plan", False),
    "7": (
        "Inspeccionar campos de un endpoint",
        "src.use_case.uc_07_inspect_endpoint_fields",
        True,
    ),
}


def show_menu() -> None:
    print("\n=== PokeAPI Lab ===")
    # Recorro cada opcion del diccionario y marco si el caso de uso sigue pendiente.
    for option, (label, _, is_available) in MENU_OPTIONS.items():
        pending_suffix = "" if is_available else " [pendiente]"
        print(f"{option}. {label}{pending_suffix}")
    print("0. Finalizar")


def run_use_case(module_path: str) -> None:
    # Importo el modulo segun la opcion elegida en el menu.
    module = import_module(module_path)
    # Todos los casos de uso deberian exponer una funcion main().
    use_case_main = getattr(module, "main", None)

    if not callable(use_case_main):
        print("El caso de uso seleccionado no expone una funcion main().")
        return

    print()
    # Si encontro main(), lo ejecuto.
    use_case_main()


def main() -> None:
    # Este bucle mantiene vivo el menu hasta que el usuario elija salir.
    while True:
        show_menu()
        selected_option = input("Selecciona una opcion: ").strip()

        if selected_option == "0":
            print("Programa finalizado.")
            return

        selected_use_case = MENU_OPTIONS.get(selected_option)
        if selected_use_case is None:
            print("Opcion invalida. Intenta de nuevo.")
            continue

        # Aqui separo el texto visible del path real del modulo a ejecutar.
        label, module_path, is_available = selected_use_case
        if not is_available:
            print(f"\n{label} sigue pendiente de implementacion.")
            input("\nPresiona Enter para volver al menu...")
            continue

        print(f"\nEjecutando: {label}")
        run_use_case(module_path)
        input("\nPresiona Enter para volver al menu...")


if __name__ == "__main__":
    # Si corro este archivo directo, arranca el menu.
    main()
