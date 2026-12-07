import threading
import time
import random

def studying():
    for i in range(1, 4):
        print(f"Studying chapter {i}  ")
        time.sleep(1)
    print("Finished studying!")


def exercising():
    for i in range(1, 4):
        print(f"Doing exercise set {i} ")
        time.sleep(1.2)
    print(" Finished exercising!")


def playing():
    for i in range(1, 4):
        print(f"Playing game round {i}...")
        time.sleep(0.8)
    print("Finished playing!")


print("Part 1")

t1 = threading.Thread(target=studying)
t2 = threading.Thread(target=exercising)
t3 = threading.Thread(target=playing)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All done\n")


# part 2 - downloading files

def download(name, size):
    print(f"Downloading {name}...")
    done = 0
    while done < size:
        time.sleep(random.uniform(0.3, 0.7))
        done = done + random.randint(5, 15)
        if done > size:
            done = size
        print(f"{name} - {done}/{size} MB")
    print(f"{name} downloaded")


print("Part 2")

d1 = threading.Thread(target=download, args=("movie.mp4", 50))
d2 = threading.Thread(target=download, args=("song.mp3", 20))
d3 = threading.Thread(target=download, args=("notes.pdf", 30))

d1.start()
d2.start()
d3.start()

d1.join()
d2.join()
d3.join()

print("All files downloaded")
