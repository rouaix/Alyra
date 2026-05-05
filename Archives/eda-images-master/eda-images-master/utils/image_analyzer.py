"""
Module utilitaire pour l'analyse avancée d'images
Contient les fonctions de traitement et d'analyse spécialisées
"""

import numpy as np
import cv2
from skimage import feature, measure, filters, segmentation
from sklearn.cluster import KMeans, DBSCAN
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Any, Optional

class AdvancedImageAnalyzer:
    """Analyseur d'images avec fonctionnalités avancées"""
    
    @staticmethod
    def extract_texture_features(image: np.ndarray, radius: int = 3, n_points: int = 24) -> Dict[str, float]:
        """
        Extraction de caractéristiques de texture avec Local Binary Pattern
        
        Args:
            image: Image en niveaux de gris
            radius: Rayon pour LBP
            n_points: Nombre de points d'échantillonnage
            
        Returns:
            Dict avec les caractéristiques de texture
        """
        if len(image.shape) == 3:
            gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        else:
            gray = image.copy()
        
        # Local Binary Pattern
        lbp = feature.local_binary_pattern(gray, n_points, radius, method='uniform')
        
        # Histogramme LBP
        lbp_hist, _ = np.histogram(lbp.ravel(), bins=n_points + 2, range=(0, n_points + 2))
        lbp_hist = lbp_hist.astype(float)
        lbp_hist /= (lbp_hist.sum() + 1e-7)  # Normalisation
        
        # Gray Level Co-occurrence Matrix features
        glcm_props = AdvancedImageAnalyzer._calculate_glcm_properties(gray)
        
        # Statistiques de texture
        texture_stats = {
            'lbp_uniformity': np.sum(lbp_hist ** 2),
            'lbp_entropy': -np.sum(lbp_hist * np.log2(lbp_hist + 1e-7)),
            'contrast_glcm': glcm_props['contrast'],
            'homogeneity_glcm': glcm_props['homogeneity'],
            'energy_glcm': glcm_props['energy'],
            'correlation_glcm': glcm_props['correlation']
        }
        
        return texture_stats
    
    @staticmethod
    def _calculate_glcm_properties(gray: np.ndarray) -> Dict[str, float]:
        """Calcul des propriétés GLCM simplifiées"""
        # Version simplifiée sans skimage.feature.greycomatrix pour éviter les dépendances
        
        # Calcul de matrices de co-occurrence basiques
        h, w = gray.shape
        
        # Matrice horizontale (offset [0,1])
        pairs_h = []
        for i in range(h):
            for j in range(w-1):
                pairs_h.append((gray[i,j], gray[i,j+1]))
        
        # Statistiques basées sur les paires
        pairs_h = np.array(pairs_h)
        
        # Propriétés approximatives
        diff_h = np.abs(pairs_h[:, 0] - pairs_h[:, 1])
        
        properties = {
            'contrast': np.mean(diff_h ** 2),
            'homogeneity': np.mean(1.0 / (1.0 + diff_h)),
            'energy': np.mean(pairs_h[:, 0] * pairs_h[:, 1]) / 255.0,
            'correlation': np.corrcoef(pairs_h[:, 0], pairs_h[:, 1])[0, 1] if len(pairs_h) > 1 else 0.0
        }
        
        return properties
    
    @staticmethod
    def analyze_color_harmony(image: np.ndarray, n_colors: int = 8) -> Dict[str, Any]:
        """
        Analyse de l'harmonie colorimétrique
        
        Args:
            image: Image RGB
            n_colors: Nombre de couleurs à analyser
            
        Returns:
            Dict avec les métriques d'harmonie
        """
        # Conversion en HSV
        hsv = cv2.cvtColor(image, cv2.COLOR_RGB2HSV)
        
        # Extraction des couleurs dominantes
        pixels = image.reshape(-1, 3)
        kmeans = KMeans(n_clusters=n_colors, random_state=42, n_init=10)
        kmeans.fit(pixels)
        
        colors_rgb = kmeans.cluster_centers_.astype(int)
        colors_hsv = cv2.cvtColor(colors_rgb.reshape(1, -1, 3), cv2.COLOR_RGB2HSV).reshape(-1, 3)
        
        # Analyse des teintes
        hues = colors_hsv[:, 0]
        saturations = colors_hsv[:, 1]
        values = colors_hsv[:, 2]
        
        # Calcul de l'harmonie
        hue_variance = np.var(hues)
        saturation_mean = np.mean(saturations)
        value_range = np.max(values) - np.min(values)
        
        # Détection de schémas colorimetriques
        hue_diffs = []
        for i in range(len(hues)):
            for j in range(i+1, len(hues)):
                diff = min(abs(hues[i] - hues[j]), 180 - abs(hues[i] - hues[j]))
                hue_diffs.append(diff)
        
        hue_diffs = np.array(hue_diffs)
        
        # Classification des schémas
        complementary_score = np.sum((hue_diffs > 170) & (hue_diffs < 190)) / len(hue_diffs)
        triadic_score = np.sum((hue_diffs > 110) & (hue_diffs < 130)) / len(hue_diffs)
        analogous_score = np.sum(hue_diffs < 30) / len(hue_diffs)
        
        harmony_analysis = {
            'dominant_colors_rgb': colors_rgb.tolist(),
            'dominant_colors_hsv': colors_hsv.tolist(),
            'hue_variance': float(hue_variance),
            'saturation_mean': float(saturation_mean),
            'value_range': float(value_range),
            'complementary_score': float(complementary_score),
            'triadic_score': float(triadic_score),
            'analogous_score': float(analogous_score),
            'harmony_index': float(1.0 / (1.0 + hue_variance/100.0))  # Index d'harmonie simplifié
        }
        
        return harmony_analysis
    
    @staticmethod
    def detect_image_complexity(image: np.ndarray) -> Dict[str, float]:
        """
        Détection de la complexité visuelle de l'image
        
        Args:
            image: Image RGB
            
        Returns:
            Dict avec les métriques de complexité
        """
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        # Complexité basée sur l'entropie
        hist, _ = np.histogram(gray, bins=256, range=(0, 256))
        hist = hist / np.sum(hist)
        entropy = -np.sum(hist * np.log2(hist + 1e-7))
        
        # Complexité basée sur les gradients
        grad_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
        grad_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
        gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)
        gradient_complexity = np.mean(gradient_magnitude)
        
        # Complexité basée sur la segmentation
        try:
            segments = segmentation.felzenszwalb(image, scale=100, sigma=0.5, min_size=50)
            n_segments = len(np.unique(segments))
            segmentation_complexity = n_segments / (image.shape[0] * image.shape[1] / 1000)  # Normalisé
        except:
            segmentation_complexity = 0.0
        
        # Analyse de fréquences (FFT)
        f_transform = np.fft.fft2(gray)
        f_shift = np.fft.fftshift(f_transform)
        magnitude_spectrum = np.log(np.abs(f_shift) + 1)
        frequency_complexity = np.std(magnitude_spectrum)
        
        complexity_metrics = {
            'entropy': float(entropy),
            'gradient_complexity': float(gradient_complexity),
            'segmentation_complexity': float(segmentation_complexity),
            'frequency_complexity': float(frequency_complexity),
            'overall_complexity': float(np.mean([
                entropy/8.0,  # Normalisé sur 8 (max entropy pour 256 bins)
                gradient_complexity/100.0,  # Approximation de normalisation
                segmentation_complexity,
                frequency_complexity/10.0  # Approximation de normalisation
            ]))
        }
        
        return complexity_metrics
    
    @staticmethod
    def analyze_composition(image: np.ndarray) -> Dict[str, Any]:
        """
        Analyse de la composition de l'image (règle des tiers, etc.)
        
        Args:
            image: Image RGB
            
        Returns:
            Dict avec les métriques de composition
        """
        h, w = image.shape[:2]
        gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)
        
        # Points de la règle des tiers
        third_h = h // 3
        third_w = w // 3
        
        # Zones de la règle des tiers
        zones = {
            'top_left': gray[:third_h, :third_w],
            'top_center': gray[:third_h, third_w:2*third_w],
            'top_right': gray[:third_h, 2*third_w:],
            'middle_left': gray[third_h:2*third_h, :third_w],
            'center': gray[third_h:2*third_h, third_w:2*third_w],
            'middle_right': gray[third_h:2*third_h, 2*third_w:],
            'bottom_left': gray[2*third_h:, :third_w],
            'bottom_center': gray[2*third_h:, third_w:2*third_w],
            'bottom_right': gray[2*third_h:, 2*third_w:]
        }
        
        # Calcul de l'intensité moyenne par zone
        zone_intensities = {name: float(np.mean(zone)) for name, zone in zones.items()}
        
        # Points d'intérêt (intersections des tiers)
        interest_points = [
            (third_w, third_h), (2*third_w, third_h),
            (third_w, 2*third_h), (2*third_w, 2*third_h)
        ]
        
        # Mesure de l'activité aux points d'intérêt
        interest_activity = []
        for x, y in interest_points:
            # Zone 5x5 autour du point d'intérêt
            region = gray[max(0, y-2):min(h, y+3), max(0, x-2):min(w, x+3)]
            activity = np.std(region) if region.size > 0 else 0
            interest_activity.append(float(activity))
        
        # Balance de l'image (centre de masse)
        y_coords, x_coords = np.mgrid[:h, :w]
        total_weight = np.sum(gray)
        center_of_mass_x = np.sum(x_coords * gray) / total_weight if total_weight > 0 else w//2
        center_of_mass_y = np.sum(y_coords * gray) / total_weight if total_weight > 0 else h//2
        
        # Distance du centre de masse au centre géométrique
        geometric_center_x, geometric_center_y = w//2, h//2
        balance_offset = np.sqrt((center_of_mass_x - geometric_center_x)**2 + 
                               (center_of_mass_y - geometric_center_y)**2)
        
        composition_analysis = {
            'zone_intensities': zone_intensities,
            'interest_points_activity': interest_activity,
            'rule_of_thirds_score': float(np.mean(interest_activity)),
            'center_of_mass': [float(center_of_mass_x), float(center_of_mass_y)],
            'balance_offset': float(balance_offset),
            'balance_score': float(1.0 / (1.0 + balance_offset/100.0))  # Score de balance normalisé
        }
        
        return composition_analysis
    
    @staticmethod
    def calculate_aesthetic_score(image: np.ndarray) -> Dict[str, float]:
        """
        Calcul d'un score esthétique basé sur plusieurs critères
        
        Args:
            image: Image RGB
            
        Returns:
            Dict avec les scores esthétiques
        """
        # Analyse des différentes composantes
        harmony = AdvancedImageAnalyzer.analyze_color_harmony(image)
        complexity = AdvancedImageAnalyzer.detect_image_complexity(image)
        composition = AdvancedImageAnalyzer.analyze_composition(image)
        
        # Calcul des scores normalisés
        harmony_score = harmony['harmony_index']
        complexity_score = min(1.0, complexity['overall_complexity'])  # Complexité optimale vers 0.6-0.8
        composition_score = composition['balance_score']
        
        # Score esthétique global (moyenne pondérée)
        aesthetic_score = (
            0.3 * harmony_score +
            0.3 * (1.0 - abs(complexity_score - 0.7) / 0.7) +  # Penalise complexité trop haute/basse
            0.4 * composition_score
        )
        
        scores = {
            'harmony_score': float(harmony_score),
            'complexity_score': float(complexity_score),
            'composition_score': float(composition_score),
            'overall_aesthetic_score': float(aesthetic_score),
            'aesthetic_grade': AdvancedImageAnalyzer._grade_aesthetic_score(aesthetic_score)
        }
        
        return scores
    
    @staticmethod
    def _grade_aesthetic_score(score: float) -> str:
        """Attribution d'une note qualitative au score esthétique"""
        if score >= 0.8:
            return "Excellente"
        elif score >= 0.6:
            return "Bonne"
        elif score >= 0.4:
            return "Moyenne"
        elif score >= 0.2:
            return "Faible"
        else:
            return "Très faible"
    
    @staticmethod
    def batch_analysis(images: List[np.ndarray], include_advanced: bool = True) -> List[Dict[str, Any]]:
        """
        Analyse en lot d'images
        
        Args:
            images: Liste d'images RGB
            include_advanced: Inclure les analyses avancées
            
        Returns:
            Liste de dictionnaires d'analyses
        """
        results = []
        
        for i, image in enumerate(images):
            try:
                analysis = {}
                
                if include_advanced:
                    analysis['texture'] = AdvancedImageAnalyzer.extract_texture_features(image)
                    analysis['color_harmony'] = AdvancedImageAnalyzer.analyze_color_harmony(image)
                    analysis['complexity'] = AdvancedImageAnalyzer.detect_image_complexity(image)
                    analysis['composition'] = AdvancedImageAnalyzer.analyze_composition(image)
                    analysis['aesthetic'] = AdvancedImageAnalyzer.calculate_aesthetic_score(image)
                
                analysis['status'] = 'success'
                results.append(analysis)
                
            except Exception as e:
                results.append({
                    'status': 'error',
                    'error_message': str(e),
                    'image_index': i
                })
        
        return results 