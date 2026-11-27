import os
import glob
import csv

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

pasta = os.path.expanduser("~/atividades/C50/C50train")

arquivos = glob.glob(pasta + "/**/*.txt", recursive=True)

textos = []
nomes = []

for arquivo in arquivos:
    with open(arquivo, "r", encoding="utf-8", errors="ignore") as f:
        textos.append(f.read())
        nomes.append(os.path.basename(arquivo))

print("Total de notícias:", len(textos))


vetorizador = TfidfVectorizer(
    stop_words="english",
    max_features=5000
)

matriz = vetorizador.fit_transform(textos)

print("Matriz TF-IDF:", matriz.shape)


modelo = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)

clusters = modelo.fit_predict(matriz)


with open("resultados_kmeans.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["noticia", "cluster"])

    for nome, cluster in zip(nomes, clusters):
        escritor.writerow([nome, cluster])

print("K-Means concluído!")
print("Resultados salvos em resultados_kmeans.csv")

termos = vetorizador.get_feature_names_out()

print("PALAVRAS MAIS IMPORTANTES POR CLUSTERS")

for i in range(5):

	cetroide = modelo.cluster_centers_[i]
	indices = cetroide.argsort()[-15:][::-1]
	palavras = [termos[indice] for indice in indices]

	print(f"Cluster {i}:")
	print(", ".join(palavras))

print("\nEXEMPLOS DE NOTÍCIAS POR CLUSTER")

for i in range(5):
    print(f"\n--- CLUSTER {i} ---")
    encontrados = 0

    for nome, texto, cluster in zip(nomes, textos, clusters):
        if cluster == i:
            resumo = " ".join(texto.split())[:450]

            print(f"\nArquivo: {nome}")
            print("Trecho:", resumo)

            encontrados += 1

            if encontrados == 2:
                break
