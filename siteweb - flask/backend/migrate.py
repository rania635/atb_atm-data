# migrate.py (inchangé, mais avec un message plus détaillé pour le débogage)
import os
from app import app, db, Model

def migrate_file_paths_to_db():
    pkl_files = [
        ('ridge_model.pkl', 'Régression Linéaire', 'model'),
        ('ridge_scaler.pkl', 'Régression Linéaire', 'scaler'),
        ('ridge_columns.pkl', 'Régression Linéaire', 'columns'),
        ('sarima_model.pkl', 'SARIMA', 'model'),
        ('rf_model.pkl', 'Random Forest', 'model'),
        ('rf_scaler.pkl', 'Random Forest', 'scaler'),
        ('rf_columns.pkl', 'Random Forest', 'columns'),
        ('rf_historique.pkl', 'Random Forest', 'historique'),
        ('metrics_rl.pkl', 'Régression Linéaire', 'metrics'),
        ('metrics_rf.pkl', 'Random Forest', 'metrics'),
        ('metrics_sarima.pkl', 'SARIMA', 'metrics'),
    ]

    base_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"Répertoire de base : {base_dir}")
    default_user_id = 1

    for filename, model_name, model_type in pkl_files:
        file_path = os.path.join(base_dir, filename)
        if os.path.exists(file_path):
            new_model = Model(
                user_id=default_user_id,
                model_name=model_name,
                model_type=model_type,
                file_path=file_path
            )
            db.session.add(new_model)
            print(f"Ajouté : {filename} à {file_path}")
        else:
            print(f"Fichier non trouvé : {file_path}")
    db.session.commit()
    print("Migration des chemins des fichiers .pkl terminée")

if __name__ == '__main__':
    with app.app_context():
        migrate_file_paths_to_db()