import matplotlib.pyplot as plt
from io import BytesIO
import base64

def plot_pie(data: dict, title: str):
    if not data: return ""
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.pie(data.values(), labels=data.keys(), autopct='%1.1f%%', startangle=90)
    ax.set_title(title)
    buf = BytesIO()
    plt.savefig(buf, format='png', bbox_inches='tight')
    plt.close(fig)
    buf.seek(0)
    return base64.b64encode(buf.read()).decode('utf-8')
