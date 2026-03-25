"""
Teste de geração de imagens com Together.ai (free tier, precisa de API key).

Cadastro: https://api.together.ai
Free tier: $5 de crédito inicial

Uso:
  set TOGETHER_API_KEY=sua_key_aqui
  python test_together.py
"""

import os
import base64
import requests

OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)

TOGETHER_API_KEY = os.environ.get("TOGETHER_API_KEY", "")


def generate_image(prompt: str, filename: str, model: str = "black-forest-labs/FLUX.1-schnell-Free"):
    """Gera uma imagem com Together.ai."""
    if not TOGETHER_API_KEY:
        print("ERRO: Defina TOGETHER_API_KEY como variável de ambiente.")
        print("  Cadastro grátis: https://api.together.ai")
        return None

    url = "https://api.together.xyz/v1/images/generations"
    headers = {
        "Authorization": f"Bearer {TOGETHER_API_KEY}",
        "Content-Type": "application/json",
    }
    body = {
        "model": model,
        "prompt": prompt,
        "width": 768,
        "height": 1344,
        "steps": 4,
        "n": 1,
        "response_format": "b64_json",
    }

    print(f"Gerando com {model}: {prompt[:60]}...")

    response = requests.post(url, json=body, headers=headers, timeout=120)

    if response.status_code == 200:
        data = response.json()
        b64 = data["data"][0]["b64_json"]
        img_bytes = base64.b64decode(b64)
        filepath = os.path.join(OUTPUT_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(img_bytes)
        print(f"Salvo: {filepath} ({len(img_bytes) / 1024:.0f} KB)")
        return filepath
    else:
        print(f"Erro {response.status_code}: {response.text[:200]}")
        return None


if __name__ == "__main__":
    generate_image(
        prompt="Spark plug, entire part fully visible, centered, clean white studio background, professional product photography, photorealistic",
        filename="test_together_01_spark_plug.jpg",
    )

    generate_image(
        prompt="Car alternator installed in engine bay, realistic workshop environment, detailed mechanical photography",
        filename="test_together_02_alternator.jpg",
    )

    print("\nTestes concluídos! Verifique a pasta output/")
