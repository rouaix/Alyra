import sys
import os
import time
import subprocess

from datetime import datetime

import numpy as np
import matplotlib.pyplot as plt

import tensorflow as tf

import keras
import keras_tuner as kt

from keras.datasets import mnist
from keras.models import Sequential
from keras.layers import Dense, Dropout 

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC



# Fix seeds for reproducibility
np.random.seed(42)
tf.random.set_seed(42)

print("Versions:")
print(" - numpy:", np.__version__)
print(" - tensorflow:", tf.__version__)

# Chargement des données MNIST
(x_train, y_train), (x_test, y_test) = mnist.load_data()

print(f"Form des données d'entraînement: {x_train.shape}")
print(f"Forme des étiquettes d'entraînement: {y_train.shape}")
print(f"Forme des données de test: {x_test.shape}")
print(f"Forme des étiquettes d'entraînement: {y_train.shape}")
print(f"Forme des données de test: {x_test.shape}")
print(f"Forme des étiquettes de test: {y_test.shape}")

# Visualisation de quelques échantillons du dataset
plt.figure(figsize=(10, 5))
for i in range(10):
    plt.subplot(2, 5, i+1)
    plt.imshow(x_train[i], cmap='gray')
    plt.title(f"Label: {y_train[i]}")
    plt.axis('off')
plt.tight_layout()
plt.show()

# Statistiques sur les données
print(f"Valeurs minimales des pixels: {x_train.min()} - {x_test.min()}")
print(f"Valeurs maximales des pixels: {x_train.max()} - {x_test.max()}")
print(f"Type de données: {x_train.dtype} - {x_test.dtype}")

# Distribution des classes
unique, counts = np.unique(y_train, return_counts=True)
print("Distribution des classes dans les données d'entraînement:")
for label, count in zip(unique, counts):
    print(f" - Classe {label}: {count} échantillons")

# Normalisation des pixels (0-255 -> 0-1)
x_train = x_train.astype('float32') / 255.0
x_test = x_test.astype('float32') / 255.0   

# Reshape des données pour les réseaux de neurones denses (28*28 ->784)
x_train_flat = x_train.reshape(-1, 28*28)
x_test_flat = x_test.reshape(-1, 28*28)

print(f"Forme des données d'entraînement après flatten: {x_train_flat.shape}")
print(f"Forme des données de test après flatten: {x_test_flat.shape}")

# Encodage one-hot des étiquettes
y_train_onehot = tf.keras.utils.to_categorical(y_train, num_classes=10)    
y_test_onehot = tf.keras.utils.to_categorical(y_test, num_classes=10)

print(f"Forme des étiquettes d'entraînement après one-hot: {y_train_onehot.shape}")
print(f"Forme des étiquettes de test après one-hot: {y_test_onehot.shape}")

# Création d'un ensemble de validation à partir des données d'entraînement
x_train_flat, x_val_flat, y_train_onehot, y_val_onehot = train_test_split(
    x_train_flat, y_train_onehot, test_size=0.1, random_state=42
)

print(f"Forme des données d'entraînement après split: {x_train_flat.shape}")
print(f"Forme des étiquettes d'entraînement après split: {y_train_onehot.shape}")
print(f"Forme des données de validation: {x_val_flat.shape}")
print(f"Forme des étiquettes de validation: {y_val_onehot.shape}")

# Création des pipelines pour tf.data optimisés
BATCH_SIZE = 256
BUFFER_SIZE = 10000 # Pour le buffer

# Création des datasets tensorflow
train_dataset = tf.data.Dataset.from_tensor_slices((x_train_flat, y_train_onehot))
train_dataset = train_dataset.shuffle(BUFFER_SIZE).batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

val_dataset = tf.data.Dataset.from_tensor_slices((x_val_flat, y_val_onehot))
val_dataset = val_dataset.batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

test_dataset = tf.data.Dataset.from_tensor_slices((x_test_flat, y_test_onehot))
test_dataset = test_dataset.batch(BATCH_SIZE).prefetch(tf.data.AUTOTUNE)

print("Datasets créés avec tf.data:")

# Data augmentation pour MNIST
def create_augmentation_layer():
    return tf.keras.Sequential([
        tf.keras.layers.Reshape((28, 28, 1)), # Reshape en 2D pour les transformations
        tf.keras.layers.RandomRotation(0.1), # Rotation aléatoire de 10%
        tf.keras.layers.RandomZoom(0.1), # Zoom aléatoire de 10%
        tf.keras.layers.RandomTranslation(0.1, 0.1), # Translation aléatoire de 10% horizontalement et verticalement
        tf.keras.layers.Reshape((784,)) # Retour en 1D
    ])

# Application de l'augmentation de données à l'ensemble d'entraînement
augmentation_layer = create_augmentation_layer()
augmentation_train_dataset = train_dataset.map(
    lambda x, y: (augmentation_layer(x, training=True), y),num_parallel_calls=tf.data.AUTOTUNE
    ).prefetch(tf.data.AUTOTUNE)


# Visualisation de quelques échantillons augmentés
def visualize_augmented_samples(dataset, num_samples=5):
    samples = next(iter(dataset.take(1)))
    original_samples = next(iter(train_dataset.take(1)))
    plt.figure(figsize=(num_samples*2, 4))
    for i in range(num_samples):
        # Affichage de l'échantillon original
        plt.subplot(2, num_samples, i+1)
        plt.imshow(original_samples[0][i].numpy().reshape(28, 28), cmap='gray')
        plt.title(f"Original: {np.argmax(original_samples[1][i].numpy())}")
        plt.axis('off')

        # Affichage de l'échantillon augmenté
        plt.subplot(2, num_samples, num_samples + i + 1)
        plt.imshow(samples[0][i].numpy().reshape(28, 28), cmap='gray')
        plt.title(f"Augmenté: {np.argmax(samples[1][i].numpy())}")
        plt.axis('off')

    plt.tight_layout()
    plt.show()



# Définition de trois niveaux de complexité pour les modèles de réseaux de neurones denses
def create_basic_model():
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(784,)),
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(10, activation='softmax')
    ])

    model.compile(
        optimizer='adam', 
        loss='categorical_crossentropy', 
        metrics=['accuracy']
    )

    return model

def create_intermediate_model():
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(784,)),

        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.3),

        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.3),

        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.BatchNormalization(),

        tf.keras.layers.Dense(10, activation='softmax')
    ])

    model.compile(
        optimizer= tf.keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy', 
        metrics=['accuracy']
    )

    return model

def create_advanced_model():
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(784,)),

        tf.keras.layers.Dense(512, activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.4),

        tf.keras.layers.Dense(256, activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.4),

        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.3),

        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.BatchNormalization(),

        tf.keras.layers.Dense(10, activation='softmax')
    ])
 
    optimizer = tf.keras.optimizers.Adam(
        learning_rate=0.001,
        beta_1=0.9,
        beta_2=0.999,
        epsilon=1e-07
    )

    model.compile(
        optimizer=optimizer,
        loss='categorical_crossentropy', 
        metrics=[
            'accuracy',
            tf.keras.metrics.Precision(),
            tf.keras.metrics.Recall(),
            tf.keras.metrics.AUC()
            ]
    )

    return model


model = create_intermediate_model()
model.summary()

log_dir = "logs/model_architecture"
writer = tf.summary.create_file_writer(log_dir)

tf.summary.trace_on(graph=True)

test_input = tf.zeros((1, 784))  # Exemple d'entrée pour tracer le modèle
_=model(test_input)

with writer.as_default():
    tf.summary.trace_export(
        name="model_trace",
        step=0,
        profiler_outdir=log_dir
    )

print(f"Modèle sauvegardé dans TensorBoard. Pour visualiser, exécutez la commande suivante dans votre terminal:")
print(f"tensorboard --logdir={log_dir}")
# tensorboard --logdir=logs/model_architecture

EPOCHS = 20
print(f"Politique de précision: {tf.keras.mixed_precision.global_policy().name}")

callbacks = [
    tf.keras.callbacks.ReduceLROnPlateau( # Réduction du taux d'apprentissage lorsque la validation stagne
        monitor='val_loss', 
        factor=0.5, 
        patience=2, 
        min_lr=1e-6,
        verbose=1
    ),
    tf.keras.callbacks.EarlyStopping( # Arrêt précoce si la validation ne s'améliore pas
        monitor='val_loss', 
        patience=10,
        restore_best_weights=True,
        verbose=1
    ),
    tf.keras.callbacks.ModelCheckpoint( # Sauvegarde du meilleur modèle
        filepath='best_model.keras',
        monitor='val_accuracy', 
        save_best_only=True,
        verbose=1
    ),
    tf.keras.callbacks.TensorBoard( # Journalisation pour TensorBoard
        log_dir='logs/training',
        histogram_freq=1,
        update_freq='epoch'
    )
]

start_time = time.time()

history = model.fit(
    train_dataset,
    epochs=EPOCHS,
    validation_data=val_dataset,
    callbacks=callbacks,
    verbose=1
)

end_time = time.time()
training_time = end_time - start_time

print(f"Temps d'entraînement: {training_time:.2f} secondes")    
print(f"Temps moyen par époque: {training_time / EPOCHS:.2f} secondes")


def plot_training_history(history):
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    axes[0, 0].plot(history.history['accuracy'], label='Entraînement Accuracy')
    axes[0, 0].plot(history.history['val_accuracy'], label='Validation')
    axes[0, 0].set_title('Précision')
    axes[0, 0].set_xlabel('Époques')
    axes[0, 0].set_ylabel('Précision')
    axes[0, 0].legend()
    axes[0 ,0].grid(True)

    axes[0, 1].plot(history.history['loss'], label='Entraînement Loss')
    axes[0, 1].plot(history.history['val_loss'], label='Validation')
    axes[0, 1].set_title('Perte')
    axes[0, 1].set_xlabel('Époques')
    axes[0, 1].set_ylabel('Perte')
    axes[0, 1].legend()
    axes[0, 1].grid(True)

    if 'lr' in history.history:
        axes[1, 1].plot(history.history['lr'], label='Taux d\'apprentissage')
        axes[1, 1].set_title('Taux d\'apprentissage')
        axes[1, 1].set_xlabel('Époques')
        axes[1, 1].set_ylabel('Taux d\'apprentissage')
        axes[1, 1].legend()
        axes[1, 1].grid(True)

    if 'precision' in history.history:
        axes[1, 0].plot(history.history['precision'], label='Entraînement Precision')
        axes[1, 0].plot(history.history['val_precision'], label='Validation')
        axes[1, 0].set_title('Précision')
        axes[1, 0].set_xlabel('Époques')
        axes[1, 0].set_ylabel('Précision')
        axes[1, 0].legend()
        axes[1, 0].grid(True)

    plt.tight_layout()
    plt.show()

plot_training_history(history)

model_save_path = 'mnist_dense_model.keras'
model.save(model_save_path)
print(f"Modèle sauvegardé dans: {model_save_path}")

loaded_model = tf.keras.models.load_model(model_save_path)
print("Modèle chargé avec succès.")

# Evaluation du modèle chargé sur le dataset de test
test_results = loaded_model.evaluate(test_dataset, verbose=1)
print(f"Résultats sur le dataset de test:")
print(f"Perte: {test_results[0]:.4f}")
print(f"Précision: {test_results[1]:.4f}")

# Affichage des métriques supplémentaires si elles sont présentes
if len(test_results) > 2:
    metric_names = loaded_model.metrics_names
    max_index = min(len(test_results), len(metric_names))
    for i in range(2, len(test_results)):
        print(f"{metric_names[i]}: {test_results[i]:.4f}")


# Génération de la matrice de confusion
from sklearn.metrics import confusion_matrix, classification_report
import seaborn as sns

# Obtenir les prédictions du modèle sur le dataset de test
y_pred_prob = loaded_model.predict(test_dataset)
y_pred = np.argmax(y_pred_prob, axis=1)
y_true = np.argmax(y_test_onehot, axis=1)

# Calcul de la matrice de confusion
cm = confusion_matrix(y_true, y_pred)

# Afficher la matrice de confusion
plt.figure(figsize=(10, 8))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=range(10), yticklabels=range(10))
plt.xlabel('Prédictions')
plt.ylabel('Vérité térrain')
plt.title('Matrice de confusion')
plt.show()

# Affichage du rapport de classification
print("Rapport de classification:")
print(classification_report(y_true, y_pred, digits=4))

# Analyse des erreurs de classification
def plot_misclassified_exemples(x_test, y_true, y_pred, num_exemples=25):
    misclassified_indices = np.where(y_true != y_pred)[0]
    if len(misclassified_indices) > num_exemples:
        selected_indices = np.random.choice(misclassified_indices, size=num_exemples, replace=False)
    else:
        selected_indices = misclassified_indices

    # Créer une grille pour afficher les exemples mal classifiés
    row = int(np.ceil(np.sqrt(num_exemples)))
    col = int(np.ceil(num_exemples / row))  

    fig, axes = plt.subplots(row, col, figsize=(15, 15))
    axes = axes.flatten()

    for i, idx in enumerate(selected_indices):
        if i < len(axes):
            # Récupérer l'image originale (non aplatie) pour l'affichage
            img = x_test[idx].reshape(28, 28)

            # Afficher l'image
            axes[i].imshow(img, cmap='gray')
            axes[i].set_title(f"Vrai: {y_true[idx]}, Prédit: {y_pred[idx]}")
            axes[i].axis('off')

    # Masquer les axes supplémtaires
    for i in range(len(selected_indices), len(axes)):
        axes[i].axis('off')
    
    plt.tight_layout()
    plt.show()

# Visualiser les exemples mal classifiés
plot_misclassified_exemples(x_test_flat, y_true, y_pred)

# Visualisation des poids du réseau
def visualize_weights(model, layer_index=0):
    # Visualiser les poids de la première couche dense
    # Poids de la couche
    weights = model.layers[layer_index].get_weights()[0]  
    
    # Pour la première couche dense, les poids sont de forme (784)
    # Nous pouvons les visualiser comme des images de 28x28
    num_neurons = min(25,weights.shape[1])  # Visualiser les poids de 25 neurones

    plt.figure(figsize=(15, 15))
    for i in range(num_neurons):
        plt.subplot(5, 5, i+1)
        # Reshape des poids du neurone en une image 28x28
        weight_img = weights[:, i].reshape(28, 28)

        # Normaliser pour l'affichage
        weight_img = (weight_img - weight_img.min()) / (weight_img.max() - weight_img.min())

        plt.imshow(weight_img, cmap='viridis')
        plt.title(f"Neurone {i}")
        plt.axis('off')

    plt.tight_layout()
    plt.suptitle('Visualisation des poids de la première couche dense', y=1.02)
    plt.show()

# Visualiser les poids de la première couche dense
visualize_weights(model)


# Optimisation des hyperparamètres
# Utilisation de Keras Tuner pour l'optimisation des hyperparamètres
from keras import keras_tuner as kt

def build_model_for_tuning(hp):
    """Modèle de base pour l'optimisation des hyperparamètres avec Keras Tuner."""
    model = tf.keras.Sequential()

    # Couche d'entrée
    model.add(tf.keras.layers.Input(shape=(784,)))

    # Couches cachées avec hyperparamètres pour le nombre de neurones, le taux de dropout et le nombre de couches
    # Hyperparamètre pour le nombre de couches cachées
    for i in range(hp.Int('num_layers', 1, 4)):
        model.add(tf.keras.layers.Dense(
            units=hp.Int(f'units_{i}', min_value=64, max_value=512, step=64),
            activation=hp.Choice(f'activation_{i}', values=['relu', 'selu', 'elu'])
            ))

        # Dropout (taux à optimiser)
        model.add(tf.keras.layers.Dropout(
            rate=hp.Float(f'dropout_{i}', min_value=0.0, max_value=0.5, step=0.1))
            )

    # Couche de sortie
    model.add(tf.keras.layers.Dense(10, activation='softmax'))

    # Optimiseur (type de taux d'apprentissage à optimiser)
    optimizer_type = hp.Choice('optimizer', values=['adam', 'rmsprop', 'sgd'])
    learning_rate = hp.Float('learning_rate', min_value=1e-4, max_value=1e-2, sampling='log')

    if optimizer_type == 'adam':
        optimizer = tf.keras.optimizers.Adam(learning_rate=learning_rate)
    elif optimizer_type == 'rmsprop':
        optimizer = tf.keras.optimizers.RMSprop(learning_rate=learning_rate)
    elif optimizer_type == 'sgd':
        optimizer = tf.keras.optimizers.SGD(learning_rate=learning_rate)

    model.compile(
        optimizer=optimizer,
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model  

# Configuration de la recherche d'hyperparamètres avec Keras Tuner
tuner = kt.Hyperband(
    build_model,
    objective='val_accuracy',
    max_epochs=10,
    factor=3,
    directory='hyperparameter_tuning',
    project_name='mnist_dense'
)

# Recherche des meilleurs hyperparamètres
tuner.search(
    train_dataset,
    epochs=10,
    validation_data=val_dataset,
    callbacks=[tf.keras.callbacks.EarlyStopping(monitor='val_loss', patience=3)]
)

# Afficher les meilleurs hyperparamètres trouvés
best_hps = tuner.get_best_hyperparameters(num_trials=1)[0]
print("Meilleurs hyperparamètres trouvés:")
for param, value in best_hps.values.items():
    print(f" - {param}: {value}")   

# Construire le modèle avec les meilleurs hyperparamètres et l'entraîner
best_model = tuner.hypermodel.build(best_hps)
best_model.fit(
    train_dataset,
    epochs=EPOCHS,
    validation_data=val_dataset,
    callbacks=callbacks
)

# Techniques avancées de régularisation
def create_regularized_model():
    # Création d'un modèle avec différentes techniques de régularisation
    model = tf.keras.Sequential([
        tf.keras.layers.Input(shape=(784,)),

        # Couche dense avec régularisation L1 et L2
        tf.keras.layers.Dense(
            512, 
            activation='relu', 
            kernel_regularizer=tf.keras.regularizers.l1_l2(l1=1e-5, l2=1e-4),
            bias_regularizer=tf.keras.regularizers.l2(1e-4),
            activity_regularizer=tf.keras.regularizers.l2(1e-5),
        ),

        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.4),

        # Couche dense avec régularisation
        tf.keras.layers.Dense(
            256, 
            activation='relu', 
            kernel_regularizer=tf.keras.regularizers.l1_l2(l1=1e-5, l2=1e-4),
        ),

        tf.keras.layers.BatchNormalization(),
        tf.keras.layers.Dropout(0.4),

        # Couche dense finale
        tf.keras.layers.Dense(10, activation='softmax')
    ])
        
    # Compilation du modèle
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss='categorical_crossentropy',
        metrics=['accuracy']
    )

    return model

