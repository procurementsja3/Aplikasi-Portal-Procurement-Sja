import re

def main():
    with open('index.html', 'r', encoding='utf-8') as f:
        content = f.read()

    original_length = len(content)

    # 1. Update CSS style in <head>
    css_addition = """
        /* =====================================================================
           PAGINATION FOOTER BARS: LIGHT & DARK MODE CONTRAST ENHANCEMENT
           Fixes dull/washed-out gray background and low-contrast text in dark mode
           ===================================================================== */
        .pagination-footer-bar {
            background-color: #f8fafc !important;
            border-color: #e2e8f0 !important;
        }
        .pagination-footer-bar p {
            color: #475569 !important;
        }
        .pagination-footer-bar p span,
        .pagination-footer-bar span.font-bold,
        .pagination-footer-bar span.font-semibold {
            color: #0f172a !important;
            font-weight: 700 !important;
        }
        .pagination-footer-bar button {
            background-color: #ffffff !important;
            border-color: #cbd5e1 !important;
            color: #334155 !important;
        }
        .pagination-footer-bar button:hover:not(:disabled) {
            background-color: #f1f5f9 !important;
            color: #0f172a !important;
            border-color: #94a3b8 !important;
        }

        /* DARK MODE: Deep dark slate background, bright white numbers, clean silver text */
        html.dark .pagination-footer-bar {
            background-color: #0f172a !important;
            border-color: #1e293b !important;
        }
        html.dark .bg-slate-50\\/50,
        html.dark .bg-slate-50\\/80,
        html.dark .bg-slate-50\\/90 {
            background-color: #0f172a !important;
        }
        html.dark .pagination-footer-bar p {
            color: #cbd5e1 !important;
        }
        html.dark .pagination-footer-bar p span,
        html.dark [id*="page-info"],
        html.dark [id*="total-info"],
        html.dark #opname-page-info,
        html.dark #opname-total-info,
        html.dark #hist-page-number-lots,
        html.dark #hist-page-number-sessions {
            color: #ffffff !important;
            font-weight: 700 !important;
        }
        html.dark #hist-page-info-lots,
        html.dark #hist-page-info-sessions {
            color: #cbd5e1 !important;
            font-weight: 500 !important;
        }
        html.dark .pagination-footer-bar button {
            background-color: #1e293b !important;
            border-color: #334155 !important;
            color: #e2e8f0 !important;
            box-shadow: 0 1px 2px rgba(0, 0, 0, 0.4) !important;
        }
        html.dark .pagination-footer-bar button:hover:not(:disabled) {
            background-color: #334155 !important;
            border-color: #475569 !important;
            color: #ffffff !important;
        }
        html.dark .pagination-footer-bar button:disabled {
            opacity: 0.35 !important;
            background-color: #131d2e !important;
            border-color: #1e293b !important;
            color: #64748b !important;
            cursor: not-allowed !important;
        }
"""

    if "/* PAGINATION FOOTER BARS: LIGHT & DARK MODE CONTRAST ENHANCEMENT */" not in content:
        # Add before </style> in the first style block
        first_style_end = content.find("</style>")
        if first_style_end != -1:
            content = content[:first_style_end] + css_addition + "\n    " + content[first_style_end:]
            print("Added pagination CSS rules.")

    # 2. Update dashboard table paginations
    dash_replacements = [
        # summary-page-info
        (
            '<div class="p-4 bg-slate-50/50 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="summary-page-info" class="font-semibold text-slate-700">0 - 0</span> dari <span id="summary-total-info" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevSummaryPage()" id="btn-summary-prev" class="px-3 py-1.5 rounded-md bg-white border border-slate-200 text-slate-600 hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextSummaryPage()" id="btn-summary-next" class="px-3 py-1.5 rounded-md bg-white border border-slate-200 text-slate-600 hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar p-4 bg-slate-50 dark:bg-slate-900/90 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="summary-page-info" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="summary-total-info" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevSummaryPage()" id="btn-summary-prev" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextSummaryPage()" id="btn-summary-next" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # summary-keluar-page-info
        (
            '<div class="p-4 bg-slate-50/50 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="summary-keluar-page-info" class="font-semibold text-slate-700">0 - 0</span> dari <span id="summary-keluar-total-info" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevSummaryKeluarPage()" id="btn-summary-keluar-prev" class="px-3 py-1.5 rounded-md bg-white border border-slate-200 text-slate-600 hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextSummaryKeluarPage()" id="btn-summary-keluar-next" class="px-3 py-1.5 rounded-md bg-white border border-slate-200 text-slate-600 hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar p-4 bg-slate-50 dark:bg-slate-900/90 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="summary-keluar-page-info" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="summary-keluar-total-info" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevSummaryKeluarPage()" id="btn-summary-keluar-prev" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextSummaryKeluarPage()" id="btn-summary-keluar-next" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # dash-po-page-info
        (
            '<div class="p-4 bg-slate-50/50 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="dash-po-page-info" class="font-semibold text-slate-700">0 - 0</span> dari <span id="dash-po-total-info" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevDashPOPage()" id="btn-dash-po-prev" class="px-3 py-1.5 rounded-md bg-white border border-slate-200 text-slate-600 hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextDashPOPage()" id="btn-dash-po-next" class="px-3 py-1.5 rounded-md bg-white border border-slate-200 text-slate-600 hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar p-4 bg-slate-50 dark:bg-slate-900/90 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="dash-po-page-info" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="dash-po-total-info" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevDashPOPage()" id="btn-dash-po-prev" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextDashPOPage()" id="btn-dash-po-next" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # dash-page-info
        (
            '<div class="p-4 bg-slate-50/50 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-100"><p class="text-sm text-slate-500"><span id="dash-page-info" class="font-semibold text-slate-700">0 - 0</span> dari <span id="dash-total-info" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevDashPage()" id="btn-dash-prev" class="px-3 py-1.5 bg-white border border-slate-200 rounded hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextDashPage()" id="btn-dash-next" class="px-3 py-1.5 bg-white border border-slate-200 rounded hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar p-4 bg-slate-50 dark:bg-slate-900/90 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="dash-page-info" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="dash-total-info" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevDashPage()" id="btn-dash-prev" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextDashPage()" id="btn-dash-next" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # dash-keluar-page-info
        (
            '<div class="p-4 bg-slate-50/50 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-100"><p class="text-sm text-slate-500"><span id="dash-keluar-page-info" class="font-semibold text-slate-700">0 - 0</span> dari <span id="dash-keluar-total-info" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevDashKeluarPage()" id="btn-dash-keluar-prev" class="px-3 py-1.5 bg-white border border-slate-200 rounded hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextDashKeluarPage()" id="btn-dash-keluar-next" class="px-3 py-1.5 bg-white border border-slate-200 rounded hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar p-4 bg-slate-50 dark:bg-slate-900/90 flex flex-col sm:flex-row justify-between items-center gap-3 border-t border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="dash-keluar-page-info" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="dash-keluar-total-info" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevDashKeluarPage()" id="btn-dash-keluar-prev" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextDashKeluarPage()" id="btn-dash-keluar-next" class="px-3.5 py-1.5 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 hover:text-slate-900 dark:hover:text-white disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        )
    ]

    for old, new in dash_replacements:
        if old in content:
            content = content.replace(old, new)
            print("Replaced dashboard pagination")
        else:
            print("Warning: old pattern not found in dashboard")

    # 3. Update transaction and other paginations
    trans_replacements = [
        # page-info-permintaan (Line ~1597)
        (
            '<div class="flex flex-col sm:flex-row items-center justify-between mt-4 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="page-info-permintaan" class="font-semibold text-slate-700">0 - 0</span> dari <span id="total-info-permintaan" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button type="button" onclick="prevPagePermintaan()" id="btn-prev-permintaan" class="px-4 py-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button type="button" onclick="nextPagePermintaan()" id="btn-next-permintaan" class="px-4 py-2 rounded-lg bg-white border border-slate-200 hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar flex flex-col sm:flex-row items-center justify-between mt-4 gap-4 bg-slate-50 dark:bg-slate-900/80 p-4 rounded-xl border border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="page-info-permintaan" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="total-info-permintaan" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button type="button" onclick="prevPagePermintaan()" id="btn-prev-permintaan" class="px-4 py-2 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button type="button" onclick="nextPagePermintaan()" id="btn-next-permintaan" class="px-4 py-2 rounded-lg bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # page-info-permintaan-dash (Line ~1630)
        (
            '<div class="flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="page-info-permintaan-dash" class="font-semibold text-slate-700">0 - 0</span> dari <span id="total-info-permintaan-dash" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevPagePermintaanDash()" id="btn-prev-permintaan-dash" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextPagePermintaanDash()" id="btn-next-permintaan-dash" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 dark:bg-slate-900/80 p-4 rounded-xl border border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="page-info-permintaan-dash" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="total-info-permintaan-dash" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevPagePermintaanDash()" id="btn-prev-permintaan-dash" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextPagePermintaanDash()" id="btn-next-permintaan-dash" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # page-info-po (Line ~1683)
        (
            '<div class="flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="page-info-po" class="font-semibold text-slate-700">0 - 0</span> dari <span id="total-info-po" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevPagePO()" id="btn-prev-po" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextPagePO()" id="btn-next-po" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 dark:bg-slate-900/80 p-4 rounded-xl border border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="page-info-po" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="total-info-po" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevPagePO()" id="btn-prev-po" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextPagePO()" id="btn-next-po" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # page-info (Line ~1816)
        (
            '<div class="flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="page-info" class="font-semibold text-slate-700">0 - 0</span> dari <span id="total-info" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button onclick="prevPage()" id="btn-prev" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button onclick="nextPage()" id="btn-next" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 dark:bg-slate-900/80 p-4 rounded-xl border border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="page-info" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="total-info" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button onclick="prevPage()" id="btn-prev" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button onclick="nextPage()" id="btn-next" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # page-info-pengeluaran (Line ~1894)
        (
            '<div class="flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-100"><p class="text-sm text-slate-500">Menampilkan <span id="page-info-pengeluaran" class="font-semibold text-slate-700">0 - 0</span> dari <span id="total-info-pengeluaran" class="font-semibold text-slate-700">0</span></p><div class="flex gap-2"><button type="button" onclick="prevPagePengeluaran()" id="btn-prev-pengeluaran" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button type="button" onclick="nextPagePengeluaran()" id="btn-next-pengeluaran" class="px-4 py-2 bg-white border border-slate-200 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 dark:bg-slate-900/80 p-4 rounded-xl border border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="page-info-pengeluaran" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="total-info-pengeluaran" class="font-bold text-slate-900 dark:text-white px-1">0</span></p><div class="flex gap-2"><button type="button" onclick="prevPagePengeluaran()" id="btn-prev-pengeluaran" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button type="button" onclick="nextPagePengeluaran()" id="btn-next-pengeluaran" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # page-info-fifo (Line ~1911)
        (
            '<div class="flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-100"><p class="text-sm text-emerald-700 font-semibold bg-emerald-100/50 px-4 py-2 rounded-lg"><span id="page-info-fifo">0 - 0</span> dari <span id="total-info-fifo">0</span> stok aktif</p><div class="flex gap-2"><button type="button" onclick="prevPageFifo()" id="btn-prev-fifo" class="px-4 py-2 bg-white border border-slate-200 text-slate-600 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-left"></i></button><button type="button" onclick="nextPageFifo()" id="btn-next-fifo" class="px-4 py-2 bg-white border border-slate-200 text-slate-600 rounded-lg hover:bg-slate-50"><i class="ph ph-caret-right"></i></button></div></div>',
            '<div class="pagination-footer-bar flex flex-col sm:flex-row justify-between items-center mt-4 gap-4 bg-slate-50 dark:bg-slate-900/80 p-4 rounded-xl border border-slate-200/80 dark:border-slate-800 transition-colors"><p class="text-sm text-emerald-700 dark:text-emerald-400 font-semibold bg-emerald-100/60 dark:bg-emerald-950/60 px-4 py-2 rounded-lg border border-emerald-200/60 dark:border-emerald-800/60"><span id="page-info-fifo" class="font-bold text-emerald-800 dark:text-emerald-300">0 - 0</span> dari <span id="total-info-fifo" class="font-bold text-emerald-800 dark:text-emerald-300">0</span> stok aktif</p><div class="flex gap-2"><button type="button" onclick="prevPageFifo()" id="btn-prev-fifo" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-left font-bold text-base"></i></button><button type="button" onclick="nextPageFifo()" id="btn-next-fifo" class="px-4 py-2 bg-white dark:bg-slate-800 border border-slate-200 dark:border-slate-700 text-slate-700 dark:text-slate-200 rounded-lg hover:bg-slate-100 dark:hover:bg-slate-700 disabled:opacity-35 disabled:cursor-not-allowed shadow-2xs transition-all flex items-center justify-center"><i class="ph ph-caret-right font-bold text-base"></i></button></div></div>'
        ),
        # page-info-ceklist (Line ~4660)
        (
            '<p class="text-xs text-slate-500">Menampilkan <span id="page-info-ceklist" class="font-bold text-slate-700">0 - 0</span> dari <span id="total-info-ceklist" class="font-bold text-slate-700">0</span> baris data</p>',
            '<p class="text-xs font-medium text-slate-600 dark:text-slate-300">Menampilkan <span id="page-info-ceklist" class="font-bold text-slate-900 dark:text-white px-1">0 - 0</span> dari <span id="total-info-ceklist" class="font-bold text-slate-900 dark:text-white px-1">0</span> baris data</p>'
        )
    ]

    for old, new in trans_replacements:
        if old in content:
            content = content.replace(old, new)
            print("Replaced transaction pagination")
        else:
            print("Warning: old transaction pattern not found")

    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Done. Length changed from {original_length} to {len(content)}")

if __name__ == '__main__':
    main()
