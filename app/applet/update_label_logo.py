import sys

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add getKapalApiLogoSrc function if not present
    helper_code = '''
        function getKapalApiLogoSrc() {
            const el = document.getElementById('custom-logo-img') || document.getElementById('login-custom-img');
            if (el && el.src && el.src.length > 50) return el.src;
            return 'kapal_api_logo_sm.png';
        }
'''
    if 'function getKapalApiLogoSrc()' not in content:
        content = content.replace(
            "let currentPalletLabelsList = [];",
            helper_code.strip() + "\n        let currentPalletLabelsList = [];"
        )

    # 2. Update renderLocationLabel header
    old_loc_header = """                        <div class="flex items-center gap-2">
                            <div class="w-10 h-10 bg-emerald-800 text-white rounded-lg flex items-center justify-center font-black text-xl shadow-xs border border-emerald-900 shrink-0">
                                ☕
                            </div>
                            <div>
                                <h1 class="text-[13px] font-black tracking-tight leading-none uppercase text-slate-950">PT. SANTOS JAYA ABADI</h1>"""

    new_loc_header = """                        <div class="flex items-center gap-2.5">
                            <div class="w-12 h-12 flex items-center justify-center shrink-0">
                                <img src="${getKapalApiLogoSrc()}" alt="Logo Kapal Api" class="w-full h-full object-contain" />
                            </div>
                            <div>
                                <h1 class="text-[13px] font-black tracking-tight leading-none uppercase text-slate-950">PT. SANTOS JAYA ABADI</h1>"""

    content = content.replace(old_loc_header, new_loc_header)

    # 3. Update renderPalletLabel header
    old_pal_header = """                        <div class="flex items-center gap-2.5">
                            <div class="w-11 h-11 bg-emerald-800 text-white rounded-lg flex items-center justify-center font-black text-2xl shadow-xs border border-emerald-900 shrink-0">
                                ☕
                            </div>
                            <div>
                                <h1 class="text-[13.5px] font-black tracking-tight leading-none uppercase text-slate-950">PT. SANTOS JAYA ABADI</h1>"""

    new_pal_header = """                        <div class="flex items-center gap-2.5">
                            <div class="w-12 h-12 flex items-center justify-center shrink-0">
                                <img src="${getKapalApiLogoSrc()}" alt="Logo Kapal Api" class="w-full h-full object-contain" />
                            </div>
                            <div>
                                <h1 class="text-[13.5px] font-black tracking-tight leading-none uppercase text-slate-950">PT. SANTOS JAYA ABADI</h1>"""

    content = content.replace(old_pal_header, new_pal_header)

    # 4. Update modal-qr-scan-inspection header
    old_modal_qr = """                        <div class="flex items-center gap-3">
                            <div class="w-11 h-11 bg-white/10 rounded-2xl flex items-center justify-center text-2xl border border-white/20 shrink-0">
                                ☕
                            </div>
                            <div>
                                <span class="text-[9.5px] font-black tracking-widest uppercase text-emerald-200 bg-white/15 px-2 py-0.5 rounded">SIBIKOM DIGITAL PASSPORT</span>"""

    new_modal_qr = """                        <div class="flex items-center gap-3">
                            <div class="w-11 h-11 bg-white rounded-2xl flex items-center justify-center p-1 border border-white/20 shrink-0 shadow-sm">
                                <img src="kapal_api_logo_sm.png" alt="Logo Kapal Api" class="w-full h-full object-contain" />
                            </div>
                            <div>
                                <span class="text-[9.5px] font-black tracking-widest uppercase text-emerald-200 bg-white/15 px-2 py-0.5 rounded">SIBIKOM DIGITAL PASSPORT</span>"""

    content = content.replace(old_modal_qr, new_modal_qr)

    # 5. Make downloadActiveLabelJPG async and await image decode
    old_jpg_fn = """        function downloadActiveLabelJPG() {
            const el = document.getElementById('pallet-label-printable-card');"""

    new_jpg_fn = """        async function downloadActiveLabelJPG() {
            const el = document.getElementById('pallet-label-printable-card');"""

    content = content.replace(old_jpg_fn, new_jpg_fn)

    old_jpg_clone_append = """            container.appendChild(clone);
            document.body.appendChild(container);

            html2canvas(clone, {"""

    new_jpg_clone_append = """            container.appendChild(clone);
            document.body.appendChild(container);

            const cloneImgs = clone.querySelectorAll('img');
            await Promise.all(Array.from(cloneImgs).map(img => img.complete ? Promise.resolve() : new Promise(res => { img.onload = res; img.onerror = res; })));

            html2canvas(clone, {"""

    content = content.replace(old_jpg_clone_append, new_jpg_clone_append)

    old_pdf_clone_append = """            container.appendChild(clone);
            document.body.appendChild(container);

            try {
                const canvas = await html2canvas(clone, {"""

    new_pdf_clone_append = """            container.appendChild(clone);
            document.body.appendChild(container);

            const pdfImgs = clone.querySelectorAll('img');
            await Promise.all(Array.from(pdfImgs).map(img => img.complete ? Promise.resolve() : new Promise(res => { img.onload = res; img.onerror = res; })));

            try {
                const canvas = await html2canvas(clone, {"""

    content = content.replace(old_pdf_clone_append, new_pdf_clone_append)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f'Successfully updated {filepath}')

update_file('index.html')
update_file('sibikom.html')
