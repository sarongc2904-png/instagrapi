# Instagram Lead Finder — MVP 0.1

Prueba de concepto local para exportar usernames de cuentas cuya consulta esté autorizada. Usa la API no oficial de Instagrapi; no garantiza acceso ni disponibilidad. Respeta las condiciones de Instagram y la privacidad de los usuarios.

## Ejecutar en GitHub Codespaces (Python 3.11+)

Desde la raíz de la rama feature/instagram-lead-finder:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install .
python lead_finder/export_followers.py CUENTA_AUTORIZADA --limit 50
```

En Windows PowerShell, activa el entorno con `.\.venv\Scripts\Activate.ps1`.

La contraseña se solicita de forma oculta en la terminal; no se guarda en archivos. No incluyas credenciales ni CSV en commits. El CSV se guarda por defecto en el directorio personal, fuera del repositorio. Puedes elegir otra ruta con --output. No sobrescribe archivos.

La exportación incluye username, enlace de perfil y cuenta de origen. Límite por ejecución: 100. Sin mensajes automáticos, proxies, reintentos automáticos ni mecanismos para evadir restricciones. Si Instagram rechaza la consulta, se detiene.

Estado: prototipo pendiente de instalación y prueba real. No desplegar como servicio público ni utilizar credenciales principales sin revisar dependencias y riesgos.
