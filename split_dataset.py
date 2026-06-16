import os
import shutil

source_folder = "PetImages/train"

folders = [
    "dataset/train/cats",
    "dataset/train/dogs",
    "dataset/test/cats",
    "dataset/test/dogs"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)

cat_images = [f for f in os.listdir(source_folder) if f.startswith("cat.")]
dog_images = [f for f in os.listdir(source_folder) if f.startswith("dog.")]

# 800 train cats
for img in cat_images[:800]:
    shutil.copy(os.path.join(source_folder, img), "dataset/train/cats")

# 200 test cats
for img in cat_images[800:1000]:
    shutil.copy(os.path.join(source_folder, img), "dataset/test/cats")

# 800 train dogs
for img in dog_images[:800]:
    shutil.copy(os.path.join(source_folder, img), "dataset/train/dogs")

# 200 test dogs
for img in dog_images[800:1000]:
    shutil.copy(os.path.join(source_folder, img), "dataset/test/dogs")

print("Dataset split completed!")