import time
from threading import Thread, Lock
import sys
import os

#codeByulammnrg_


lock = Lock()

def animate_text(text, delay=0.08):
    """
    Menulis teks karakter demi karakter ke konsol dengan delay untuk efek animasi.
    """
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        
        print()

def sing_lyric(lyric, delay, speed):
    """
    Menunggu waktu tunda (delay) dan kemudian menganimasikan lirik.
    """
    time.sleep(delay)
    
    animate_text(lyric, speed)

def sing_song():
    """
    Fungsi utama untuk menampilkan judul, mengatur lirik, dan menjalankan threading.
    """
    
    title = ">>>>To the Bone-Pamungkas<<<<"
    separator = "=" * 50
    
    
    
    print(f"🎵 : {title}")
    
    
    
    
    lyrics_data = [
        ("Take me home, I'm fallin' 🏡⬇️", 0.10),
        ("Love me long, I'm rollin' 💖🔄", 0.09),
        ("Losing control, body and soul 🤯💫", 0.09),
        ("Mind too for sure, I'm already yours 🧠🔒", 0.10),
        ("Walk you down, I'm all in 🚶‍♀️💍", 0.10),
        ("Hold you tight, you call and 🤗📞", 0.09),
        ("I'll take control, your body and soul ✊🔥", 0.07),
        ("Mind too for sure, I'm already yours 🧘‍♀️💞", 0.09),
    ]
    
    
    delays = [0.3, 3.9, 7.0, 10.5, 15.0, 18.5, 21.5, 24.9]
    
    threads = []
    
    
    start_time = time.time()
    print("\n...mulai bernyanyi...\n") 
    
    for i in range(len(lyrics_data)):
        lyric, speed = lyrics_data[i]
        delay = delays[i]
        
        t = Thread(target=sing_lyric, args=(lyric, delay, speed))
        threads.append(t)
        t.start()
    
    
    for thread in threads:
        thread.join()

    
    end_time = time.time()
    total_time = end_time - start_time
    print("\n")
    print(f"✅ Lagu selesai ")
    
    
if __name__ == "__main__":
    sing_song() 
    