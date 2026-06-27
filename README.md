# Retail Inventory & Transaction Management System

A robust, terminal-based stock management and invoice generation application developed in Python. This project serves as a practical implementation of **Object-Oriented Programming (OOP)** principles, simulating real-world retail business workflows, automated inventory depletion, and financial tracking.

---

## 🚀 Key Features

* **Advanced OOP Architecture:** Built entirely using classes, separation of concerns, and clean code practices.
* **Smart Data Ingestion:** Supports physical stock handling alongside seamless digital asset integration.
* **Inheritance & Polymorphism:** Utilizes a base `Produk` class extended by a `ProdukDigital` class, overriding methods to handle distinct business rules for physical vs. digital goods.
* **Automated Transaction Engine:** Real-time stock verification, automated inventory deduction, and instant net profit margin calculations.
* **Dynamic Receipt Generator:** Formats and prints structured, real-time transaction receipts utilizing Python's native `datetime` module.

---

## 🛠️ Core OOP Concepts Demonstrated

1. **Classes & Objects:** Modeled real-world retail entities (`Produk`, `PengurusanInventori`) into modular, reusable program components.
2. **Inheritance:** The `ProdukDigital` subclass inherits foundational traits from the `Produk` parent class, eliminating redundant code.
3. **Polymorphism (Method Overriding):** Overrode the `dapat_info()` method in the digital subclass to display download URLs instead of physical stock indicators.
4. **Data Encapsulation:** Encapsulated state logic within objects, using internal helper methods (e.g., `_cetak_resit`) to abstract complex transactional behavior.

---

## 💻 Tech Stack & Tools

* **Language:** Python 3.x
* **Core Modules:** `datetime`, `random`

---

## 📦 How to Run the Application

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/ayzmlamzh/retail-inventory-system.git](https://github.com/ayzmlamzh/retail-inventory-system.git)
   cd retail-inventory-system
