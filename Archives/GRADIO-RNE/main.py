# convertir un fichier excel vers json avec gradio
import gradio as gr
import pandas as pd

def excel_to_json(file_path)
    df = pd.read_excel(file_path)

    #convertir le dataframe en dictionnaire
    result = df.to_dict(orient = 'records')
    return result

#définir interface gradio
appli = gr.Interface(
    fn = excel_to_json,
    inputs = gr.file(file_count="single",type="filepath")
    outputs = gr.JSON(),
    title="Convertir un fichier excel en json",
    description ="Chargez un fichier excel et obtenez un fichier json en sortie."
)

#initialiser l'application
appli.launch()