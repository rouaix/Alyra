import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from PIL import Image, ExifTags
import cv2
from colorthief import ColorThief
from skimage import measure, filters, color
from sklearn.cluster import KMeans
import io
import os
from typing import List, Dict, Any
import tempfile

# Configuration de la page
st.set_page_config(
    page_title="Analyseur d'Images - EDA",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personnalisé pour une interface moderne
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #667eea;
        margin: 0.5rem 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: #f0f2f6;
        border-radius: 4px 4px 0px 0px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #667eea;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

class ImageAnalyzer:
    """Classe principale pour l'analyse des images"""
    
    def __init__(self):
        self.images_data = []
        self.analysis_results = {}
    
    def load_image(self, uploaded_file) -> Dict[str, Any]:
        """Charge et analyse une image"""
        try:
            # Chargement de l'image
            image = Image.open(uploaded_file)
            image_rgb = image.convert('RGB')
            
            # Conversion en array numpy pour OpenCV
            img_array = np.array(image_rgb)
            img_cv = cv2.cvtColor(img_array, cv2.COLOR_RGB2BGR)
            
            # Informations de base
            basic_info = {
                'filename': uploaded_file.name,
                'format': image.format,
                'mode': image.mode,
                'width': image.width,
                'height': image.height,
                'size_bytes': len(uploaded_file.getvalue()),
                'aspect_ratio': image.width / image.height,
                'total_pixels': image.width * image.height
            }
            
            # Analyse des couleurs
            color_analysis = self.analyze_colors(img_array)
            
            # Analyse de la qualité
            quality_analysis = self.analyze_quality(img_cv)
            
            # Métadonnées EXIF si disponibles
            exif_data = self.extract_exif(image)
            
            return {
                'image': image_rgb,
                'basic_info': basic_info,
                'color_analysis': color_analysis,
                'quality_analysis': quality_analysis,
                'exif_data': exif_data,
                'raw_array': img_array
            }
            
        except Exception as e:
            st.error(f"Erreur lors du chargement de l'image {uploaded_file.name}: {str(e)}")
            return None
    
    def analyze_colors(self, img_array: np.ndarray) -> Dict[str, Any]:
        """Analyse colorimétrique de l'image"""
        # Histogrammes RGB
        hist_r = cv2.calcHist([img_array], [0], None, [256], [0, 256])
        hist_g = cv2.calcHist([img_array], [1], None, [256], [0, 256])
        hist_b = cv2.calcHist([img_array], [2], None, [256], [0, 256])
        
        # Conversion HSV
        hsv = color.rgb2hsv(img_array)
        
        # Couleurs dominantes avec K-means
        pixels = img_array.reshape(-1, 3)
        kmeans = KMeans(n_clusters=5, random_state=42)
        kmeans.fit(pixels)
        dominant_colors = kmeans.cluster_centers_.astype(int)
        
        # Statistiques colorimétriques
        color_stats = {
            'mean_rgb': np.mean(img_array, axis=(0, 1)),
            'std_rgb': np.std(img_array, axis=(0, 1)),
            'brightness': np.mean(color.rgb2gray(img_array)),
            'saturation_mean': np.mean(hsv[:, :, 1]),
            'hue_mean': np.mean(hsv[:, :, 0]),
            'dominant_colors': dominant_colors,
            'hist_r': hist_r.flatten(),
            'hist_g': hist_g.flatten(),
            'hist_b': hist_b.flatten()
        }
        
        return color_stats
    
    def analyze_quality(self, img_cv: np.ndarray) -> Dict[str, Any]:
        """Analyse de la qualité et texture de l'image"""
        # Conversion en niveaux de gris
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        
        # Netteté (variance du Laplacien)
        sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Contraste (écart-type)
        contrast = gray.std()
        
        # Détection de contours
        edges = cv2.Canny(gray, 50, 150)
        edge_density = np.sum(edges > 0) / edges.size
        
        # Texture (Local Binary Pattern approximation)
        texture_measure = filters.rank.entropy(gray, np.ones((9, 9)))
        texture_complexity = np.mean(texture_measure)
        
        return {
            'sharpness': sharpness,
            'contrast': contrast,
            'edge_density': edge_density,
            'texture_complexity': texture_complexity,
            'brightness': np.mean(gray),
            'dynamic_range': gray.max() - gray.min()
        }
    
    def extract_exif(self, image: Image.Image) -> Dict[str, Any]:
        """Extraction des métadonnées EXIF"""
        exif_data = {}
        try:
            if hasattr(image, '_getexif') and image._getexif() is not None:
                exif = image._getexif()
                for tag_id, value in exif.items():
                    tag = ExifTags.TAGS.get(tag_id, tag_id)
                    exif_data[tag] = value
        except Exception:
            pass
        return exif_data

def main():
    # En-tête principal
    st.markdown("""
    <div class="main-header">
        <h1>🖼️ Analyseur d'Images - EDA</h1>
        <p>Exploration et analyse de données visuelles</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Initialisation de l'analyseur
    if 'analyzer' not in st.session_state:
        st.session_state.analyzer = ImageAnalyzer()
        st.session_state.loaded_images = []
    
    # Sidebar pour le chargement des images
    with st.sidebar:
        st.header("📁 Chargement des Images")
        uploaded_files = st.file_uploader(
            "Sélectionnez vos images",
            type=['png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'],
            accept_multiple_files=True,
            help="Formats supportés: PNG, JPG, JPEG, GIF, BMP, TIFF"
        )
        
        if uploaded_files:
            if st.button("🔄 Analyser les Images", type="primary"):
                st.session_state.loaded_images = []
                progress_bar = st.progress(0)
                
                for i, uploaded_file in enumerate(uploaded_files):
                    with st.spinner(f"Analyse de {uploaded_file.name}..."):
                        analysis_result = st.session_state.analyzer.load_image(uploaded_file)
                        if analysis_result:
                            st.session_state.loaded_images.append(analysis_result)
                    progress_bar.progress((i + 1) / len(uploaded_files))
                
                st.success(f"✅ {len(st.session_state.loaded_images)} images analysées avec succès!")
        
        # Informations sur les images chargées
        if st.session_state.loaded_images:
            st.header("📊 Images Chargées")
            for i, img_data in enumerate(st.session_state.loaded_images):
                with st.expander(f"📷 {img_data['basic_info']['filename']}"):
                    st.write(f"**Dimensions:** {img_data['basic_info']['width']}x{img_data['basic_info']['height']}")
                    st.write(f"**Format:** {img_data['basic_info']['format']}")
                    st.write(f"**Taille:** {img_data['basic_info']['size_bytes']/1024:.1f} KB")
    
    # Interface principale
    if not st.session_state.loaded_images:
        st.info("👆 Commencez par charger des images dans la barre latérale")
        return
    
    # Onglets principaux
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Vue d'Ensemble", 
        "🎨 Analyse Colorimétrique", 
        "🔍 Qualité & Texture",
        "🖼️ Galerie Interactive",
        "📋 Rapport Détaillé"
    ])
    
    with tab1:
        display_overview(st.session_state.loaded_images)
    
    with tab2:
        display_color_analysis(st.session_state.loaded_images)
    
    with tab3:
        display_quality_analysis(st.session_state.loaded_images)
    
    with tab4:
        display_interactive_gallery(st.session_state.loaded_images)
    
    with tab5:
        display_detailed_report(st.session_state.loaded_images)

def display_overview(images_data: List[Dict]):
    """Affichage de la vue d'ensemble"""
    st.header("📈 Vue d'Ensemble des Images")
    
    # Métriques générales
    col1, col2, col3, col4 = st.columns(4)
    
    total_images = len(images_data)
    total_pixels = sum(img['basic_info']['total_pixels'] for img in images_data)
    avg_size = np.mean([img['basic_info']['size_bytes'] for img in images_data])
    formats = [img['basic_info']['format'] for img in images_data]
    
    with col1:
        st.metric("Nombre d'Images", total_images)
    with col2:
        st.metric("Pixels Totaux", f"{total_pixels:,}")
    with col3:
        st.metric("Taille Moyenne", f"{avg_size/1024:.1f} KB")
    with col4:
        st.metric("Formats Uniques", len(set(formats)))
    
    # Graphiques de distribution
    col1, col2 = st.columns(2)
    
    with col1:
        # Distribution des dimensions
        df_dims = pd.DataFrame([
            {
                'filename': img['basic_info']['filename'],
                'width': img['basic_info']['width'],
                'height': img['basic_info']['height'],
                'aspect_ratio': img['basic_info']['aspect_ratio']
            }
            for img in images_data
        ])
        
        fig = px.scatter(
            df_dims, 
            x='width', 
            y='height',
            hover_data=['filename', 'aspect_ratio'],
            title="Distribution des Dimensions",
            labels={'width': 'Largeur (px)', 'height': 'Hauteur (px)'}
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Distribution des formats
        format_counts = pd.Series(formats).value_counts()
        fig = px.pie(
            values=format_counts.values,
            names=format_counts.index,
            title="Répartition des Formats"
        )
        st.plotly_chart(fig, use_container_width=True)

def display_color_analysis(images_data: List[Dict]):
    """Affichage de l'analyse colorimétrique"""
    st.header("🎨 Analyse Colorimétrique")
    
    # Sélection d'image pour analyse détaillée
    selected_img = st.selectbox(
        "Sélectionnez une image pour l'analyse détaillée:",
        options=range(len(images_data)),
        format_func=lambda x: images_data[x]['basic_info']['filename']
    )
    
    img_data = images_data[selected_img]
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Affichage de l'image sélectionnée
        st.subheader("Image Sélectionnée")
        st.image(img_data['image'], caption=img_data['basic_info']['filename'])
        
        # Couleurs dominantes
        st.subheader("Couleurs Dominantes")
        colors = img_data['color_analysis']['dominant_colors']
        cols = st.columns(5)
        for i, color in enumerate(colors):
            with cols[i]:
                color_hex = f"#{color[0]:02x}{color[1]:02x}{color[2]:02x}"
                st.markdown(f"""
                <div style="background-color: {color_hex}; height: 50px; border-radius: 5px; border: 1px solid #ddd;"></div>
                <p style="text-align: center; font-size: 12px; margin: 5px 0;">{color_hex}</p>
                """, unsafe_allow_html=True)
    
    with col2:
        # Histogrammes RGB
        st.subheader("Histogrammes RGB")
        
        fig = make_subplots(rows=3, cols=1, 
                          subplot_titles=['Rouge', 'Vert', 'Bleu'],
                          vertical_spacing=0.1)
        
        colors_rgb = ['red', 'green', 'blue']
        hists = ['hist_r', 'hist_g', 'hist_b']
        
        for i, (color, hist_key) in enumerate(zip(colors_rgb, hists)):
            fig.add_trace(
                go.Scatter(
                    x=list(range(256)),
                    y=img_data['color_analysis'][hist_key],
                    mode='lines',
                    fill='tozeroy',
                    line=dict(color=color),
                    name=color.capitalize()
                ),
                row=i+1, col=1
            )
        
        fig.update_layout(height=600, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)
    
    # Comparaison entre toutes les images
    st.subheader("🔄 Comparaison Colorimétrique")
    
    # Métriques colorimétriques
    color_metrics = []
    for img in images_data:
        color_metrics.append({
            'filename': img['basic_info']['filename'],
            'brightness': img['color_analysis']['brightness'],
            'saturation': img['color_analysis']['saturation_mean'],
            'hue': img['color_analysis']['hue_mean'],
            'red_mean': img['color_analysis']['mean_rgb'][0],
            'green_mean': img['color_analysis']['mean_rgb'][1],
            'blue_mean': img['color_analysis']['mean_rgb'][2]
        })
    
    df_colors = pd.DataFrame(color_metrics)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.scatter(
            df_colors,
            x='brightness',
            y='saturation',
            hover_data=['filename'],
            title="Luminosité vs Saturation"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.scatter_3d(
            df_colors,
            x='red_mean',
            y='green_mean',
            z='blue_mean',
            hover_data=['filename'],
            title="Espace Colorimétrique RGB"
        )
        st.plotly_chart(fig, use_container_width=True)

def display_quality_analysis(images_data: List[Dict]):
    """Affichage de l'analyse de qualité"""
    st.header("🔍 Analyse de Qualité & Texture")
    
    # Métriques de qualité
    quality_metrics = []
    for img in images_data:
        quality_metrics.append({
            'filename': img['basic_info']['filename'],
            'sharpness': img['quality_analysis']['sharpness'],
            'contrast': img['quality_analysis']['contrast'],
            'edge_density': img['quality_analysis']['edge_density'],
            'texture_complexity': img['quality_analysis']['texture_complexity'],
            'brightness': img['quality_analysis']['brightness'],
            'dynamic_range': img['quality_analysis']['dynamic_range']
        })
    
    df_quality = pd.DataFrame(quality_metrics)
    
    # Radar chart pour la qualité
    st.subheader("📊 Profil de Qualité par Image")
    
    selected_images = st.multiselect(
        "Sélectionnez les images à comparer:",
        options=df_quality['filename'].tolist(),
        default=df_quality['filename'].tolist()[:3]
    )
    
    if selected_images:
        fig = go.Figure()
        
        # Normalisation des métriques pour le radar chart
        metrics_cols = ['sharpness', 'contrast', 'edge_density', 'texture_complexity', 'dynamic_range']
        df_normalized = df_quality.copy()
        
        for col in metrics_cols:
            df_normalized[col] = (df_normalized[col] - df_normalized[col].min()) / (df_normalized[col].max() - df_normalized[col].min())
        
        for filename in selected_images:
            row = df_normalized[df_normalized['filename'] == filename].iloc[0]
            
            fig.add_trace(go.Scatterpolar(
                r=[row['sharpness'], row['contrast'], row['edge_density'], 
                   row['texture_complexity'], row['dynamic_range'], row['sharpness']],
                theta=['Netteté', 'Contraste', 'Densité Contours', 
                       'Complexité Texture', 'Gamme Dynamique', 'Netteté'],
                fill='toself',
                name=filename
            ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 1]
                )),
            showlegend=True,
            title="Comparaison des Métriques de Qualité"
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # Matrice de corrélation des métriques
    st.subheader("🔗 Corrélations entre Métriques")
    
    correlation_matrix = df_quality[metrics_cols + ['brightness']].corr()
    
    fig = px.imshow(
        correlation_matrix,
        text_auto=True,
        aspect="auto",
        title="Matrice de Corrélation des Métriques de Qualité"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Classement des images par métrique
    st.subheader("🏆 Classement par Métrique")
    
    metric_choice = st.selectbox(
        "Choisissez une métrique pour le classement:",
        options=['sharpness', 'contrast', 'edge_density', 'texture_complexity', 'dynamic_range'],
        format_func=lambda x: {
            'sharpness': 'Netteté',
            'contrast': 'Contraste', 
            'edge_density': 'Densité des Contours',
            'texture_complexity': 'Complexité de Texture',
            'dynamic_range': 'Gamme Dynamique'
        }[x]
    )
    
    ranked_df = df_quality.sort_values(metric_choice, ascending=False)
    
    fig = px.bar(
        ranked_df,
        x='filename',
        y=metric_choice,
        title=f"Classement par {metric_choice}",
        labels={'filename': 'Image', metric_choice: 'Valeur'}
    )
    fig.update_xaxes(tickangle=45)
    
    st.plotly_chart(fig, use_container_width=True)

def display_interactive_gallery(images_data: List[Dict]):
    """Galerie interactive des images"""
    st.header("🖼️ Galerie Interactive")
    
    # Contrôles de filtrage
    st.subheader("🔧 Filtres")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        min_width = st.number_input("Largeur minimale", value=0, step=50)
        max_width = st.number_input("Largeur maximale", value=5000, step=50)
    
    with col2:
        min_height = st.number_input("Hauteur minimale", value=0, step=50)
        max_height = st.number_input("Hauteur maximale", value=5000, step=50)
    
    with col3:
        format_filter = st.multiselect(
            "Formats à inclure",
            options=list(set(img['basic_info']['format'] for img in images_data)),
            default=list(set(img['basic_info']['format'] for img in images_data))
        )
    
    # Application des filtres
    filtered_images = []
    for img in images_data:
        if (min_width <= img['basic_info']['width'] <= max_width and
            min_height <= img['basic_info']['height'] <= max_height and
            img['basic_info']['format'] in format_filter):
            filtered_images.append(img)
    
    st.write(f"**{len(filtered_images)}** images correspondent aux critères")
    
    # Affichage en grille
    if filtered_images:
        cols_per_row = st.slider("Images par ligne", 2, 6, 3)
        
        for i in range(0, len(filtered_images), cols_per_row):
            cols = st.columns(cols_per_row)
            
            for j, col in enumerate(cols):
                if i + j < len(filtered_images):
                    img_data = filtered_images[i + j]
                    
                    with col:
                        st.image(
                            img_data['image'], 
                            caption=img_data['basic_info']['filename'],
                            use_column_width=True
                        )
                        
                        # Informations rapides
                        st.write(f"📐 {img_data['basic_info']['width']}x{img_data['basic_info']['height']}")
                        st.write(f"💾 {img_data['basic_info']['size_bytes']/1024:.1f} KB")
                        st.write(f"🎨 Luminosité: {img_data['color_analysis']['brightness']:.1f}")

def display_detailed_report(images_data: List[Dict]):
    """Rapport détaillé"""
    st.header("📋 Rapport Détaillé")
    
    # Résumé exécutif
    st.subheader("📈 Résumé Exécutif")
    
    total_images = len(images_data)
    total_size = sum(img['basic_info']['size_bytes'] for img in images_data)
    avg_dimensions = np.mean([[img['basic_info']['width'], img['basic_info']['height']] for img in images_data], axis=0)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        **Dataset d'Images - Statistiques Globales**
        
        - **Nombre total d'images:** {total_images}
        - **Taille totale:** {total_size/(1024*1024):.2f} MB
        - **Dimensions moyennes:** {avg_dimensions[0]:.0f}x{avg_dimensions[1]:.0f} px
        - **Ratio moyen:** {np.mean([img['basic_info']['aspect_ratio'] for img in images_data]):.2f}
        """)
    
    with col2:
        # Distribution des formats
        formats = [img['basic_info']['format'] for img in images_data]
        format_dist = pd.Series(formats).value_counts()
        
        st.markdown("**Distribution des Formats:**")
        for fmt, count in format_dist.items():
            pct = (count / total_images) * 100
            st.write(f"- {fmt}: {count} images ({pct:.1f}%)")
    
    # Tableau de données complet
    st.subheader("📊 Données Complètes")
    
    # Préparation du dataframe complet
    complete_data = []
    for img in images_data:
        row = {
            'Nom': img['basic_info']['filename'],
            'Format': img['basic_info']['format'],
            'Largeur': img['basic_info']['width'],
            'Hauteur': img['basic_info']['height'],
            'Taille (KB)': round(img['basic_info']['size_bytes']/1024, 1),
            'Ratio': round(img['basic_info']['aspect_ratio'], 2),
            'Luminosité': round(img['color_analysis']['brightness'], 1),
            'Saturation': round(img['color_analysis']['saturation_mean'], 3),
            'Netteté': round(img['quality_analysis']['sharpness'], 1),
            'Contraste': round(img['quality_analysis']['contrast'], 1),
            'Complexité': round(img['quality_analysis']['texture_complexity'], 2)
        }
        complete_data.append(row)
    
    df_complete = pd.DataFrame(complete_data)
    st.dataframe(df_complete, use_container_width=True)
    
    # Option de téléchargement
    csv = df_complete.to_csv(index=False)
    st.download_button(
        label="📥 Télécharger le rapport CSV",
        data=csv,
        file_name="rapport_analyse_images.csv",
        mime="text/csv"
    )
    
    # Insights automatiques
    st.subheader("🔍 Insights Automatiques")
    
    insights = []
    
    # Analyse de la netteté
    sharpness_values = [img['quality_analysis']['sharpness'] for img in images_data]
    if max(sharpness_values) - min(sharpness_values) > np.std(sharpness_values) * 2:
        insights.append("⚠️ **Variabilité importante de la netteté** - Certaines images pourraient être floues")
    
    # Analyse des dimensions
    widths = [img['basic_info']['width'] for img in images_data]
    if len(set(widths)) > len(widths) * 0.8:
        insights.append("📐 **Dimensions très variables** - Considérer une normalisation des tailles")
    
    # Analyse des couleurs
    brightness_values = [img['color_analysis']['brightness'] for img in images_data]
    if np.std(brightness_values) > 50:
        insights.append("🌈 **Luminosité hétérogène** - Dataset avec des conditions d'éclairage variées")
    
    # Analyse des formats
    if len(set(formats)) > 2:
        insights.append("📁 **Formats multiples détectés** - Considérer une standardisation")
    
    for insight in insights:
        st.markdown(insight)
    
    if not insights:
        st.success("✅ **Dataset cohérent** - Aucun problème majeur détecté")

if __name__ == "__main__":
    main() 