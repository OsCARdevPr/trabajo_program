# Instrucciones para subir a GitHub

## Pasos para crear y subir el repositorio:

### 1. Crear repositorio en GitHub (manual)
1. Ve a https://github.com
2. Inicia sesión en tu cuenta
3. Haz click en el botón "+" en la esquina superior derecha
4. Selecciona "New repository"
5. Nombra el repositorio: `ejercicios-program`
6. Marca como "Public"
7. NO inicialices con README (ya tenemos uno)
8. Haz click en "Create repository"

### 2. Conectar repositorio local con GitHub
Una vez creado el repositorio, ejecuta estos comandos en la terminal:

```bash
cd "c:\Users\oscar\OneDrive\Desktop\basura\trabajo de program"
git branch -M main
git remote add origin https://github.com/TU-USUARIO/ejercicios-program.git
git push -u origin main
```

**IMPORTANTE:** Reemplaza `TU-USUARIO` con tu nombre de usuario de GitHub.

### 3. Alternativa: Usar GitHub CLI (si lo instalas)
Si instalas GitHub CLI (https://cli.github.com/), puedes usar:

```bash
cd "c:\Users\oscar\OneDrive\Desktop\basura\trabajo de program"
gh repo create ejercicios-program --public --source=. --remote=origin --push
```

## Estado actual del proyecto:
✅ Archivos creados
✅ Repositorio Git inicializado
✅ Commit inicial realizado
⏳ Pendiente: Subir a GitHub (sigue las instrucciones arriba)
