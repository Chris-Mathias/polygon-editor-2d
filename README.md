# Polygon Editor 2D

Editor de polígonos em um plano cartesiano, feito com **Pygame**. O usuário marca os vértices com
o mouse e, ao fechar o polígono, o programa calcula a **área** (fórmula do laço de Gauss), a
**orientação** dos vértices (horário ou anti-horário) e o **centroide**, que é desenhado na tela.

Atividade da disciplina de Computação Gráfica do curso de Ciência da Computação da UNIJUÍ (2026).

## Como usar

| Ação | Comando |
| --- | --- |
| Adicionar vértice | Clique dentro do plano |
| Fechar o polígono e calcular | `Enter` |
| Recomeçar | `R` |

## Como executar

Requer Python 3.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

## Estrutura

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Laço principal da janela |
| `cartesian_plane.py` | Grade e conversão entre coordenadas de tela e do plano |
| `polygon.py` | Vértices, área, orientação e centroide |
| `renderer.py` | Desenho do polígono, dos pontos, do centroide e das informações |
| `mouse_controller.py` / `keyboard_controller.py` | Entrada do usuário |
