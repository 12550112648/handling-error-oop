class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        
    def drive(self):
        print(f"The {self.brand} {self.model} is driving.")

class Car(Vehicle):
    def __init__(self, brand, model, doors):
        super().__init__(brand, model)
        self.doors = doors
        
    def honk(self):
        print("Beep! Beep!")

class Truck(Vehicle):
    def __init__(self, brand, model, load_capacity):
        super().__init__(brand, model)
        self.load_capacity = load_capacity
        
    def load(self, weight):
        # Mengecek apakah muatan melebihi kapasitas
        if weight > self.load_capacity:
            raise ValueError(f"Overload! Kapasitas maksimal {self.load_capacity} kg, tapi mencoba memuat {weight} kg.")
        print(f"Loaded {weight} kg.")

def main():
    # Memperbaiki cara pembuatan objek (menambahkan tanda sama dengan '=')
    my_car = Car("Toyota", "Corolla", 4)
    my_truck = Truck("Ford", "F-150", 1000)
    
    # Menjalankan fungsi dari mobil
    my_car.drive()
    my_car.honk()
    
    # Menjalankan fungsi dari truk
    my_truck.drive()
    
    # Menerapkan mekanisme Error Handling saat mengisi muatan
    try:
        my_truck.load(1200) # Truk dipaksa memuat 1200kg (padahal kapasitas cuma 1000kg)
    except ValueError as e:
        print(f"Terjadi kesalahan: {e}")

# Memperbaiki baris perintah untuk menjalankan program utama
if __name__ == "__main__":
    main()