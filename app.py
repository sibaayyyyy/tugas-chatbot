import streamlit as st
from engine import ChatEngine

# Pengaturan halaman
st.set_page_config(
    page_title="Logic Coffee Bot", 
    page_icon="☕", 
    layout="wide"
)

# Tambahkan CSS
st.markdown("""
<style>
    .stMetric {
        background-color: #f8f2f6;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
    }
    .stChatMessage { padding: 10px; }
</style>
""", unsafe_allow_html=True)

# Inisialisasi engine chatbot pada session streamlit
if 'engine' not in st.session_state:
    st.session_state.engine = ChatEngine()
    st.session_state.history = [{"role": "assistant", "content": st.session_state.engine.bot.greet_response}]

# Header judul web
st.title("☕ Logic Coffee Shop")
st.markdown("---")

# Layout Utama dengan 2 Tab
tab1, tab2 = st.tabs(["💬 Chat Pemesanan", "📜 Daftar Menu"])

# ==========================================
# TAB 1: CHAT PEMESANAN
# ==========================================
with tab1:
    col_chat, col_info = st.columns([2, 1])
    
    # Bagian Kanan: Informasi Keranjang Belanja
    with col_info:
        st.subheader("🛒 Keranjang")
        current_cart = st.session_state.engine.bot.cart
        
        if current_cart:
            total_bayar = 0
            for i, item in enumerate(current_cart):
                subtotal = item['price'] * item['qty']
                total_bayar += subtotal
                st.markdown(f"**{i+1}.** {item['emoji']} {item['item']}")
                st.caption(f"Qty: {item['qty']} x Rp {item['price']:,}")
            
            st.divider()
            st.metric("Total Tagihan", f"Rp {total_bayar:,}")
            
            if st.button("Kosongkan Keranjang"):
                st.session_state.engine.bot.cart = []
                st.rerun()
        else:
            st.info("Keranjang masih kosong.")
            
        st.markdown("---")
        if st.button("Reset Sistem"):
            st.session_state.clear()
            st.rerun()

    # Bagian Kiri: Percakapan Chatbot
    with col_chat:
        chat_container = st.container(height=450)
        
        # Tampilkan History Chat
        with chat_container:
            for msg in st.session_state.history:
                with st.chat_message(msg["role"]):
                    st.markdown(msg["content"])
                    
        # Input dari User
        if prompt := st.chat_input("Ketik di sini (contoh: menu, espresso, checkout)..."):
            # 1. Tampilkan input user
            st.session_state.history.append({"role": "user", "content": prompt})
            
            # 2. Proses melalui ChatEngine
            bot_reply = st.session_state.engine.reply(prompt)
            
            # 3. Simpan respon bot
            st.session_state.history.append({"role": "assistant", "content": bot_reply})
            st.rerun()

# ==========================================
# TAB 2: DAFTAR MENU
# ==========================================
with tab2:
    st.header("Daftar Menu Kami")
    st.markdown("Minuman terbaik diracik dengan *logika* dan *cinta*.")
    
    # Grid manual 3 kolom untuk menu
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### ☕ Espresso")
        st.markdown("*Kopi hitam pekat murni ekstrak biji kopi pilihan.*")
        st.metric(label="Harga", value="Rp 15,000")
        
    with col2:
        st.markdown("### ☕ Cappuccino")
        st.markdown("*Kombinasi espresso stabil dengan busa susu tebal.*")
        st.metric(label="Harga", value="Rp 20,000")
        
    with col3:
        st.markdown("### ☕ Latte")
        st.markdown("*Espresso ringan dengan dominasi susu lembut.*")
        st.metric(label="Harga", value="Rp 25,000")