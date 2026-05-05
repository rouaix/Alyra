from PIL import Image
import os   

def convert_png_to_webp(source_folder, destination_folder):
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    for filename in os.listdir(source_folder):
        if filename.lower().endswith('.png'):
            png_path = os.path.join(source_folder, filename)
            webp_filename = os.path.splitext(filename)[0]
            webp_path = os.path.join(destination_folder, webp_filename  + '.webp')

            try:
                with Image.open(png_path) as img:
                    img.save(webp_path, 'WEBP')
                    print(f'[✔️] {png_path} converti en {webp_path}')
            except Exception as e:
                    print(f'[❌] Erreur lors de la conversion de {png_path} : {e}')
                    