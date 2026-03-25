"""
Teste de geração de imagens com Pollinations.ai (100% grátis, sem API key).

Uso:
  python test_pollinations.py
"""

import os
import requests
from urllib.parse import quote

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)


def generate_image(prompt: str, filename: str, width: int = 1080, height: int = 1920, model: str = "flux"):
    """Gera uma imagem com Pollinations.ai."""
    encoded_prompt = quote(prompt)
    url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width={width}&height={height}&model={model}&nologo=true"

    print(f"Gerando: {prompt[:60]}...")
    print(f"URL: {url}")

    response = requests.get(url, timeout=120)

    if response.status_code == 200:
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(response.content)
        print(f"Salvo: {filepath} ({len(response.content) / 1024:.0f} KB)")
        return filepath
    else:
        print(f"Erro {response.status_code}: {response.text[:200]}")
        return None


if __name__ == "__main__":
    # Teste 1: Imagem fotorrealista
    generate_image(
        prompt="Brake pad, entire part fully visible, centered in frame, clean white studio background, professional product photography, photorealistic, 9:16 vertical",
        filename="test_01_brake_pad.jpg",
    )

    # Teste 2: Estilo cartoon/ilustrado
    generate_image(
        prompt="Car engine cutaway diagram, colorful cartoon illustration style, showing pistons, crankshaft, valves, educational infographic, 9:16 vertical",
        filename="test_02_engine_cartoon.jpg",
    )

    # Teste 3: Peça com defeito
    generate_image(
        prompt="Worn out timing belt showing visible cracks and damage, close-up photography, dark dramatic lighting, 9:16 vertical",
        filename="test_03_timing_belt_damaged.jpg",
    )

    print("\nTodos os testes concluídos! Verifique a pasta output/")
