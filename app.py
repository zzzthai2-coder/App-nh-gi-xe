import gradio as gr

data_xe = {
    "Honda": {"Vision": 33000000, "Air Blade": 45000000, "SH Mode": 60000000, "SH 125i/150i": 90000000, "Wave Alpha": 19000000, "Winner X": 48000000, "Lead": 42000000, "Future": 32000000},
    "Yamaha": {"Exciter 155": 50000000, "Grande": 48000000, "Janus": 30000000, "NVX 155": 56000000, "Sirius": 21000000, "FreeGo": 34000000},
    "Piaggio": {"Vespa Sprint": 85000000, "Vespa Primavera": 80000000, "Liberty": 50000000, "Medley": 80000000},
    "Suzuki": {"Raider R150": 52000000, "Satria F150": 55000000, "Burgman Street": 49000000},
    "SYM": {"Attila": 26000000, "Elegant": 18000000, "Shark": 32000000},
    "Khác": {}
}

def tinh_gia_chuan(anh_xe, hang, hang_khac, dong, dong_khac, nam_sx, km, tinh_trang, phu_tung, khu_vuc):
    ten_hang = hang_khac if hang == "Khác" else hang
    ten_dong = dong_khac if dong == "Khác" else dong
    gia_goc = data_xe.get(hang, {}).get(dong, 35000000)
    
    tuoi_xe = max(2026 - nam_sx, 0)
    gia_tri = gia_goc
    for i in range(tuoi_xe):
        he_so = 0.85 if i == 0 else 0.92
        gia_tri *= he_so
    
    gia_tri *= (1 - (km / 10000) * 0.03)
    gia_tri *= (0.6 + (tinh_trang / 10) * 0.4)
    if phu_tung == "Đã thay": gia_tri *= 0.92
    if khu_vuc in ["Hà Nội", "TP. HCM"]: gia_tri *= 1.05

    return f"🏷️ Dòng xe: {ten_hang} {ten_dong}\n💰 Giá dự báo: {max(gia_tri, 2000000):,.0f} VNĐ"

with gr.Blocks(theme='soft', title="Định giá xe") as demo:
    gr.HTML("<div style='text-align:center; background:#2c3e50; color:white; padding:20px; border-radius:10px;'><h1>🏍️ ĐỊNH GIÁ XE</h1></div>")
    with gr.Row():
        with gr.Column():
            input_image = gr.Image(label="Tải ảnh xe", type="numpy")
        with gr.Column():
            hang = gr.Dropdown(list(data_xe.keys()), label="Hãng xe", value="Honda")
            hang_khac = gr.Textbox(label="Hãng khác", visible=False)
            dong = gr.Dropdown(list(data_xe["Honda"].keys()) + ["Khác"], label="Dòng xe")
            dong_khac = gr.Textbox(label="Dòng khác", visible=False)
            nam_sx = gr.Number(label="Năm đăng ký", value=2024)
            km = gr.Slider(0, 150000, label="Số KM")
            tinh_trang = gr.Slider(1, 10, value=8, label="Tình trạng")
            phu_tung = gr.Radio(["Zin", "Đã thay"], label="Phụ tùng", value="Zin")
            khu_vuc = gr.Dropdown(["TP. HCM", "Hà Nội", "Đà Nẵng", "Tỉnh khác"], label="Khu vực")
            btn = gr.Button("🔍 TÍNH TOÁN GIÁ", variant="primary")
            output = gr.Textbox(label="KẾT QUẢ")
            gr.Markdown("<p style='text-align:center;'><i>⚠️ Lưu ý: Giá chỉ mang tính chất tham khảo.</i></p>")

    def update_dong(h):
        ds = list(data_xe.get(h, {}).keys()) + ["Khác"]
        return gr.update(choices=ds, value=ds[0]), gr.update(visible=(h == "Khác"))

    hang.change(update_dong, hang, [dong, hang_khac])
    dong.change(lambda x: gr.update(visible=(x == "Khác")), dong, dong_khac)
    btn.click(tinh_gia_chuan, [input_image, hang, hang_khac, dong, dong_khac, nam_sx, km, tinh_trang, phu_tung, khu_vuc], output)

demo.launch(server_name="0.0.0.0", server_port=10000)
