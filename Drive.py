class Car:
    # ... (giữ nguyên __init__ và accelerate từ câu 2)
    def __init__(self, registration_number, max_speed):
        self.registration_number = registration_number
        self.max_speed = max_speed
        self.current_speed = 0
        self.travelled_distance = 0

    def accelerate(self, speed_change):
        self.current_speed = max(0, min(self.current_speed + speed_change, self.max_speed))

    def drive(self, hours):
        self.travelled_distance += self.current_speed * hours

# Test thử theo ví dụ đề bài
car = Car("ABC-123", 142)
car.current_speed = 60
car.travelled_distance = 2000
car.drive(1.5)
print(f"New distance: {car.travelled_distance} km") # Kết quả sẽ là 2090.0