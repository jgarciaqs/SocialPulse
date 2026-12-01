@echo off
echo Ejecutando filtro de prueba para SocialPulse...
python scripts\filtrado\filtrar.py --inicio 2023-01-01 --fin 2024-12-31 --idiomas es en --fuentes "HELLDIVERS" --palabras "juego" "game"
pause