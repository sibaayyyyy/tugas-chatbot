class FSM:

    def __init__(self):
        self.cart = []
        self.greet_response = (
            "Halo ☕ Selamat datang di Logic Coffee Shop\n\n"
            "Ketik **'menu'** untuk melihat daftar menu."
        )

    def process(self, message):
        message = message.lower()

        if message == "menu":
            return """
            Menu tersedia:
            - ☕ **Espresso** - Rp15.000
            - ☕ **Cappuccino** - Rp20.000
            - ☕ **Latte** - Rp25.000
            
            *Ketik nama menu untuk memesan atau **'checkout'** untuk menyelesaikan.*
            """

        elif "espresso" in message:
            self.cart.append({"item": "Espresso", "price": 15000, "emoji": "☕", "qty": 1})
            return "Espresso ditambahkan ke keranjang!"

        elif "cappuccino" in message:
            self.cart.append({"item": "Cappuccino", "price": 20000, "emoji": "☕", "qty": 1})
            return "Cappuccino ditambahkan ke keranjang!"

        elif "latte" in message:
            self.cart.append({"item": "Latte", "price": 25000, "emoji": "☕", "qty": 1})
            return "Latte ditambahkan ke keranjang!"

        elif message == "checkout":
            if not self.cart:
                return "Keranjang kamu masih kosong, silakan pilih menu terlebih dahulu."
            total_item = len(self.cart)
            return f"Pesanan berhasil diproses ({total_item} item)! Terima kasih telah berbelanja."

        return "Maaf, saya tidak mengerti. Silakan ketik 'menu' atau pilih kopi yang tersedia."