from flask import Flask, render_template, request, redirect 
import os
import pandas as pd
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    table_data = None
    chart_labels = []
    chart_values = []

    if request.method == 'POST':
        file = request.files['file']
        if file.filename.endswith('.csv'):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)

            df = pd.read_csv(filepath)

            # Convertir DataFrame a lista de listas (para tabla)
            table_data = {
                "columns": df.columns.tolist(),
                "rows": df.values.tolist()
            }

            # Para el gráfico, usamos la primera columna como etiquetas,
            # y la segunda columna numérica como valores
            if len(df.columns) >= 2:
                chart_labels = df[df.columns[0]].astype(str).tolist()
                chart_values = df[df.columns[2]].tolist()

                
    return render_template('index.html',
                        table_data=table_data,
                        chart_labels=chart_labels,
                        chart_values=chart_values)


if __name__ == '__main__':
    app.run(debug=True)