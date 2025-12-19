## **Cahier des Charges : RINVI**
**Nom du projet** : **RINVI** (Reconnaissance Intelligente et Vision par IA)
**Type** : Application de détection d'objets en temps réel ou sur images statiques, basée sur le deep learning (YOLOv5/v8).

---

### **1. Contexte et Objectifs**
- **Objectif principal** : Développer une application légère et performante de **détection d'objets** utilisant YOLOv5/v8, optimisée pour fonctionner sur un PC avec GPU intégré (Radeon Vega).
- **Cas d'usage** :
  - Détection d'objets dans des images ou vidéos (ex : reconnaissance de visages, d'animaux, d'objets du quotidien, ou de déchets recyclables).
  - Utilisation possible en éducation, sécurité, ou gestion environnementale.
- **Public cible** : Développeurs, étudiants, ou entreprises souhaitant intégrer une solution de vision par ordinateur sans besoin de matériel haut de gamme.

---

### **2. Spécifications Techniques**

#### **2.1. Environnement de Développement**
- **Langage** : Python 3.8+
- **Bibliothèques principales** :
  - **PyTorch** (entraînement et inférence)
  - **OpenCV** (traitement d'images/vidéos)
  - **Ultralytics YOLOv5/v8** (modèle de détection)
  - **ONNX Runtime** (optimisation pour GPU AMD)
  - **Streamlit/Gradio** (interface utilisateur)
- **Matériel** :
  - **CPU** : AMD Ryzen 7 3750H (4 cœurs, 8 threads)
  - **GPU** : Radeon Vega Mobile (via ROCm ou ONNX Runtime)
  - **RAM** : 16 Go

#### **2.2. Fonctionnalités Clés**
| **Fonctionnalité**               | **Description**                                                                                     |
|-----------------------------------|-----------------------------------------------------------------------------------------------------|
| Détection d'objets en temps réel | Utilisation de YOLOv5/v8 pour détecter des objets dans des images ou vidéos.                          |
| Interface utilisateur interactive | Interface Streamlit/Gradio pour téléverser des images ou utiliser la webcam en direct.                |
| Optimisation pour GPU intégré     | Conversion du modèle en ONNX pour une inférence optimisée sur Radeon Vega.                          |
| Personnalisation du dataset       | Possibilité d'entraîner le modèle sur un dataset personnalisé (ex : déchets, animaux, etc.).      |
| Mesure des performances           | Affichage des métriques (FPS, précision) et visualisation des détections en temps réel.            |

#### **2.3. Dataset**
- **Options** :
  - Dataset public (ex : COCO, Pascal VOC) pour une démo générique.
  - Dataset personnalisé (ex : déchets recyclables, animaux) créé avec **Roboflow** ou **LabelImg**.
- **Prétraitement** :
  - Redimensionnement, augmentation de données (rotation, flip, etc.).

---

### **3. Livrables**

| **Livrable**               | **Description**                                                                                     | **Format**               |
|----------------------------|-----------------------------------------------------------------------------------------------------|--------------------------|
| Code source Python         | Scripts pour l'entraînement, l'inférence, et l'interface utilisateur.                              | `.py`                   |
| Modèle YOLOv5/v8 entraîné  | Fichier du modèle (`.pt` ou `.onnx`).                                                              | `.pt`/`.onnx`           |
| Documentation technique    | Guide d'installation, d'utilisation, et d'entraînement du modèle.                                  | `README.md`             |
| Dataset personnalisé       | Dataset annoté et prêt pour l'entraînement (si applicable).                                        | `.zip`/`.yaml`          |
| Interface de démonstration | Application Streamlit/Gradio pour tester RINVI en direct.                                           | Script `.py` ou lien    |

---

### **4. Étapes du Projet**

#### **4.1. Préparation de l'Environnement**
- Installer PyTorch, OpenCV, Ultralytics YOLOv5/v8, et ONNX Runtime.
- Configurer l'environnement pour utiliser le GPU Radeon Vega.

#### **4.2. Préparation du Dataset**
- Choisir ou créer un dataset annoté.
- Diviser le dataset en ensembles d'entraînement, validation, et test.

#### **4.3. Entraînement du Modèle**
- Sélectionner une architecture YOLOv5/v8 légère (ex : `yolov5s` ou `yolov8n`).
- Entraîner le modèle sur le dataset avec PyTorch.
- Convertir le modèle en ONNX pour l'optimisation.

#### **4.4. Développement de l'Interface**
- Créer un script CLI pour l'analyse d'images.
- Développer une interface Streamlit/Gradio pour une démo interactive.

#### **4.5. Tests et Validation**
- Tester le modèle sur des images/vidéos de test.
- Mesurer la précision (mAP) et les performances (FPS).

---

### **5. Critères de Réussite**
- Le modèle détecte les objets avec une **précision > 70%** (mAP) sur le dataset de test.
- L'inférence s'exécute en **temps réel (> 10 FPS)** sur votre PC.
- L'interface utilisateur est **intuitive et sans bug**.

---

### **6. Ressources et Outils**
- **Tutoriels** :
  - [Ultralytics YOLOv5 Docs](https://docs.ultralytics.com/)
  - [Roboflow pour l'annotation](https://roboflow.com/)
- **Bibliothèques Python** :
  - `torch`, `torchvision`, `opencv-python`, `ultralytics`, `onnxruntime`, `streamlit`
- **Matériel** :
  - Utiliser ONNX Runtime pour exploiter le GPU Radeon Vega.

---

### **7. Planning Prévisionnel**

| **Étape**                     | **Durée Estimée** |
|-------------------------------|-------------------|
| Préparation de l'environnement | 1 jour            |
| Préparation du dataset         | 2-3 jours         |
| Entraînement du modèle         | 2-4 jours         |
| Développement de l'interface  | 1-2 jours         |
| Tests et validation            | 1 jour            |

---

### **8. Risques et Solutions**
| **Risque**                     | **Solution**                                                                                     |
|--------------------------------|-------------------------------------------------------------------------------------------------|
| Performances limitées sur GPU intégré | Utiliser des modèles légers (YOLOv5s/v8n) et ONNX Runtime pour l'optimisation.                |
| Dataset de mauvaise qualité     | Utiliser Roboflow pour l'annotation et l'augmentation de données.                                |
| Problèmes de compatibilité GPU | Vérifier la compatibilité de ROCm/ONNX Runtime avec Radeon Vega avant l'entraînement.            |

---

### **9. Identité Visuelle**
- **Nom** : **RINVI** (Reconnaissance Intelligente et Vision par IA)
- **Logo** : Un œil stylisé avec des éléments de circuit imprimé ou d'IA (à créer avec un outil comme Canva ou Figma).
- **Slogan** : *"Voir l'invisible, comprendre l'essentiel."*
