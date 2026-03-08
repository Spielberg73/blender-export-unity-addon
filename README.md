# Blender to Unity Export Addon

Addon para exportar modelos FBX/OBJ desde Blender hacia Unity.

**Version 2.0** — By David Spielberg
E-mail: codewarriorsgr@hotmail.com

---

## Instrucciones (Español)

### Instalación

1. Descarga el archivo `.zip` desde la sección **Releases** de este repositorio.
2. Abre Blender y ve a **Edit > Preferences > Add-ons**.
3. Haz clic en **Install**, selecciona el `.zip` descargado y pulsa **Install Add-on**.
4. Activa el addon en la lista de Add-ons.
5. Verás una nueva pestaña llamada **Unity Export** en el panel lateral (N) del modo de vista 3D.

### Cómo usarlo

1. Selecciona el objeto o los objetos que deseas exportar.
2. Abre el panel lateral (N) y ve a la pestaña **Unity Export**.
3. Elige el formato de exportación: **FBX** u **OBJ**.
4. (Opcional) Escribe un nombre personalizado para el archivo.
5. Haz clic en **Export**.

El archivo se guardará en la carpeta del archivo `.blend`, o en la ruta personalizada que hayas configurado.

### Características

- Exportación rápida a FBX y OBJ optimizada para Unity
- Compatible con Unity 2020+
- **Nombre de archivo personalizado** para cada exportación
- **Ruta de exportación configurable** (en el panel o en las preferencias del addon)
- **Opciones avanzadas**: animaciones, armaduras, modificadores, materiales, escala global, suavizado
- **Exportación por lotes**: archivo único, archivos individuales por objeto, o por colección
- **Filtro de tipo de objeto**: exporta solo mallas (excluye cámaras, luces, etc.)
- **Detección automática de armaduras** vinculadas a mallas seleccionadas
- Interfaz organizada con sub-paneles desplegables
- Preferencias del addon para valores por defecto

---

## Instructions (English)

### Installation

1. Download the `.zip` file from the **Releases** section of this repository.
2. Open Blender and go to **Edit > Preferences > Add-ons**.
3. Click **Install**, select the downloaded `.zip`, and click **Install Add-on**.
4. Activate the add-on in the Add-ons list.
5. You will see a new tab called **Unity Export** in the side panel (N) of the 3D view.

### How to Use

1. Select the object(s) you want to export.
2. Open the side panel (N) and go to the **Unity Export** tab.
3. Choose the export format: **FBX** or **OBJ**.
4. (Optional) Enter a custom filename.
5. Click **Export**.

The file will be saved in the `.blend` file directory, or in the custom path you configured.

### Features

- Fast FBX and OBJ export optimized for Unity
- Compatible with Unity 2020+
- **Custom filename** for each export
- **Configurable export path** (in the panel or addon preferences)
- **Advanced options**: animations, armatures, modifiers, materials, global scale, smoothing
- **Batch export**: single file, individual files per object, or by collection
- **Object type filter**: export only meshes (skip cameras, lights, etc.)
- **Automatic armature detection** for meshes with armature modifiers
- Organized UI with collapsible sub-panels
- Addon preferences for default settings

---

## Addon Preferences

Go to **Edit > Preferences > Add-ons**, find **Blender to Unity Exporter**, and expand it to configure:

- **Default Export Path** — Default directory for all exports
- **Default Format** — FBX or OBJ
- **Show Notifications** — Toggle export notifications

---

## Contribute

This project is open to improvements! If you want to contribute:

1. Fork the repository
2. Create a branch: `git checkout -b new-feature`
3. Make your changes and commit
4. Submit a Pull Request

## License

This addon is distributed under the MIT license. You are free to use, modify, and share it.
