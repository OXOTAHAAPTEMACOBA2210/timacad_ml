import json
import io
import contextlib
import base64
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

with open("task3.ipynb", "r", encoding="utf-8") as f:
    nb = json.load(f)

# Mock display to capture outputs
global_env = {}

exec_count = 1
for cell in nb["cells"]:
    if cell["cell_type"] != "code":
        continue
    code = "".join(cell["source"])
    if not code.strip():
        continue
    
    # Filter magic commands
    clean_lines = [l for l in code.splitlines() if not l.strip().startswith("%")]
    clean_code = "\n".join(clean_lines)

    stdout_buf = io.StringIO()
    cell["outputs"] = []
    cell["execution_count"] = exec_count

    # Captured display items
    display_items = []
    def custom_display(*args):
        for a in args:
            display_items.append(a)

    global_env["display"] = custom_display

    try:
        with contextlib.redirect_stdout(stdout_buf):
            # check if plt figure was created
            plt.close('all')
            exec(clean_code, global_env)
            
            # Check if any figures were produced by plt
            figs = [plt.figure(n) for n in plt.get_fignums()]
            if figs:
                for fig in figs:
                    buf = io.BytesIO()
                    fig.savefig(buf, format='png', bbox_inches='tight')
                    buf.seek(0)
                    b64_img = base64.b64encode(buf.read()).decode('utf-8')
                    cell["outputs"].append({
                        "output_type": "display_data",
                        "data": {
                            "image/png": b64_img,
                            "text/plain": ["<Figure size ...>"]
                        },
                        "metadata": {}
                    })
                plt.close('all')

        stdout_val = stdout_buf.getvalue()
        if stdout_val:
            cell["outputs"].append({
                "output_type": "stream",
                "name": "stdout",
                "text": [l + "\n" for l in stdout_val.splitlines()]
            })

        for item in display_items:
            if isinstance(item, (pd.DataFrame, pd.Series)):
                html_repr = item.to_html()
                text_repr = str(item)
                cell["outputs"].append({
                    "output_type": "execute_result",
                    "execution_count": exec_count,
                    "data": {
                        "text/html": [html_repr],
                        "text/plain": [text_repr]
                    },
                    "metadata": {}
                })
    except Exception as e:
        print(f"Error in cell: {e}")

    exec_count += 1

with open("task3.ipynb", "w", encoding="utf-8") as f:
    json.dump(nb, f, ensure_ascii=False, indent=2)

print("task3.ipynb successfully populated with all executed outputs and plots!")
