# NextVideosAI

Projeto de testes para geração de imagens com APIs gratuitas de IA.

## APIs Testadas

| API | Custo | Key | Modelos |
|---|---|---|---|
| Pollinations.ai | Grátis | Não precisa | Flux, DALL-E 3, Turbo |
| Together.ai | Free tier | Sim | Flux Schnell, SDXL |
| Stability AI | Free tier | Sim | Stable Diffusion |

## Como usar

```bash
pip install -r requirements.txt
python test_pollinations.py
```

## Estrutura

```
NextVideosAI/
├── test_pollinations.py    # Teste com Pollinations.ai (sem key)
├── test_together.py        # Teste com Together.ai (free tier)
├── output/                 # Imagens geradas
├── requirements.txt
└── README.md
```
