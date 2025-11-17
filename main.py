import cv2
import numpy as np
import matplotlib.pyplot as plt

# Görüntüyü yükle 
# Bu Python kodunun çalışması için aynı dizinde bu isimde bir dosyanın olması gerekir.
try:
    I = cv2.imread('Cicek.jpg')
    # OpenCV BGR formatında yükler, bu nedenle RGB'ye çeviriyoruz
    I = cv2.cvtColor(I, cv2.COLOR_BGR2RGB)
except Exception as e:
    print(f"Hata: 'Cicek.jpg' dosyası bulunamadı veya yüklenemedi. {e}")
    # Kodun geri kalanını çalıştırabilmek için bir yer tutucu (placeholder) oluştur
    # Ancak gerçek bir görüntü olmadan sonuçlar anlamsız olacaktır.
    I = np.zeros((596, 400, 3), dtype=np.uint8) # Varsayılan boyutlar

if I.size == 0:
    print("Görüntü yüklenemedi. Çıkılıyor.")

    pass # Ya da exit()

# Yapılan deneysel ölçümle kamera parametreleri şöyle belirlendi
fx = 400  # yatay odak uzaklığı (pixel)
fy = 400  # dikey odak uzaklığı (pixel)
Z = 300   # Cismin konduğu mesafe (mm)

# RGB matrislerini ayır (NumPy kullanarak)
# Görüntü (Yükseklik, Genişlik, Kanal) şeklindedir
R = I[:, :, 0]
G = I[:, :, 1]
B = I[:, :, 2]

# Maximum değer ile gri ölçekli resim oluşturma

MaxMatrix = np.max(I, axis=2)

# Eşikleme (Segmentasyon)
Esik = 150


# (MaxMatrix > Esik) ifadesi, True/False değerlerinden oluşan bir matris döndürür.
# .astype(np.uint8) ile True=1, False=0 olacak şekilde ikili bir matrise dönüştürülür.
CicekBolge = (MaxMatrix > Esik).astype(np.uint8)
   
# Bölge alanı hesabı
# Sekmente edilen nokta sayısı
# NumPy'da 'sum' fonksiyonu (Na=sum(sum(CicekBolge))) karşılığıdır.
Na = np.sum(CicekBolge)

# Bölgenin Z uzaklıktaki düzlem üzerinde kesit alanı
A = Na * (Z**2) / (fx * fy)

print(f' Bölge alanı = {A:.2f} mm^2 ') # İki ondalık basamağa yuvarlanmış çıktı

# --- Görüntüleri Göster (Matplotlib Kullanarak) ---


plt.figure(1)
plt.imshow(I)
plt.colorbar()
plt.title('Orijinal Resim')

plt.figure(2)

plt.imshow(R, cmap='gray') 
plt.colorbar()
plt.title('R Kanal')

plt.figure(3)
plt.imshow(G, cmap='gray')
plt.colorbar()
plt.title('G Kanal')

plt.figure(4) 
plt.imshow(B, cmap='gray')
plt.colorbar()
plt.title('B Kanal')

plt.figure(5) 
plt.imshow(MaxMatrix, cmap='gray')
plt.colorbar()
plt.title('Maksimum Değer')

plt.figure(6)

plt.imshow(CicekBolge, cmap='gray') 
plt.colorbar()
plt.title('Segmente Olan Binary Görüntü')

# Tüm pencereleri göstermek için Matplotlib'in show() fonksiyonunu çağır
plt.show()