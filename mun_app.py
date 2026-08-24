import sys, json, os
from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtMultimedia import QSound
try:
    from PyQt5.QtGui import QDesktopServices
except:
    from PyQt5.QtCore import QDesktopServices

# === DİL ===
LANG = {
    'tr': {'title': 'MUN Delege Yönetimi', 'add': 'Delege Ekle', 'delegates': 'Delegeler', 'settings': 'Ayarlar',
           'name': 'Ad:', 'country': 'Ülke:', 'photo': 'Fotoğraf', 'no_photo': 'Fotoğraf Yok', 'select': 'Seç',
           'save': 'Kaydet', 'close': 'Kapat', 'delete': 'Sil', 'edit': 'Düzenle', 'speak': 'Konuşma İzni',
           'info': 'Bilgi', 'penalties': 'Cezalar', 'edit_photo': 'Fotoğraf Düzenle', 'yellow': 'Sarı Kart',
           'red': 'Kırmızı Kart', 'banned': 'YASAKLI', 'give_y': 'Sarı Ver', 'give_r': 'Kırmızı Ver',
           'rem_y': 'Sarı Kaldır', 'rem_r': 'Kırmızı Kaldır', 'speech': 'Konuşma', 'start': 'Başlat',
           'pause': 'Duraklat', 'resume': 'Devam', 'reset': 'Sıfırla', 'show': 'Ekranı Aç', 'hide': 'Ekranı Kapat',
           'quick': 'Hızlı:', 'manual': 'Manuel:', 'min': 'dk', 'sec': 'sn', 'del_banned': 'DELEGE YASAKLI',
           'total': 'Toplam', 'speeches': 'Konuşma', 'avg': 'Ortalama', 'confirm_del': 'silinsin mi?',
           'ok': 'Tamam', 'warn': 'Uyarı', 'two_y': '2 sarı = Kırmızı', 'added': 'Eklendi!',
           'conf_y': 'Sarı kart ver?', 'conf_r': 'Kırmızı kart ver?', 'conf_ry': 'Sarı kaldır?', 'conf_rr': 'Kırmızı kaldır?',
           'saved': 'Kaydedildi!', 'mod_scr': 'Moderatör Ekranı', 'proj_scr': 'Projeksiyon', 'full': 'Tam Ekran',
           'none': 'Yok', 'screen': 'Ekran', 'sel_bg': 'Arkaplan Seç', 'clear': 'Temizle', 'edit_bg': 'Düzenle',
           'no_del': 'Delege yok', 'ops': 'İşlemler', 'zoom': 'Yakınlaştır', 'pos': 'Konum', 'rst': 'Sıfırla',
           'no_card': 'Kart yok!', 'can_speak': 'Konuşabilir!', 'still_ban': 'Hala yasaklı!', 'saver': 'Koruyucu',
           'preview': 'Önizle', 'add_card': 'Kart Ver', 'rem_card': 'Kart Kaldır', 'stats': 'İstatistik',
           'help': 'Yardım', 'help_title': 'Yardım Rehberi', 'quick_start': 'Hızlı Başlangıç',
           'step1': '1. "Delege Ekle" butonuna tıklayarak yeni delege oluşturun',
           'step2': '2. Delegenin adını ve temsil ettiği ülkeyi girin',
           'step3': '3. Fotoğraf seçin ve "Düzenle" ile çerçeveye sığdırın',
           'step4': '4. Delege kartına tıklayıp "Konuşma İzni" verin',
           'step5': '5. Süreyi ayarlayıp "Başlat" ile sayacı çalıştırın',
           'step6': '6. "Ekranı Aç" ile delegeyi projeksiyone yansıtın',
           'penalty_info': 'Ceza Kartları Sistemi',
           'yellow_info': '• Sarı Kart: Küçük ihlaller için verilir\n• 2 sarı kart otomatik olarak 1 kırmızı karta dönüşür\n• Sarı kart alan delege konuşmaya devam edebilir',
           'red_info': '• Kırmızı Kart: Ciddi ihlaller için verilir\n• Kırmızı kart alan delege YASAKLANIR\n• Yasaklı delege konuşma izni alamaz\n• Kırmızı kart kaldırılırsa yasak kalkar',
           'screen_info': 'Ekran ve Projeksiyon Ayarları', 
           'screen_desc': '• Ayarlar menüsünden moderatör ve projeksiyon ekranlarını seçin\n• Tam ekran modu ile projeksiyon optimize edilir\n• Ekran koruyucu için GIF veya resim arkaplan ekleyin\n• Arkaplanı zoom ve konum ile ayarlayın',
           'photo_info': 'Fotoğraf Düzenleme',
           'photo_desc': '• Zoom: %5 ile %500 arası yakınlaştırma\n• X/Y Konum: Fotoğrafı çerçeve içinde kaydırma\n• Sıfırla: Varsayılan ayarlara dön\n• Önizleme anında güncellenir',
           'delegate_info': 'Delege Yönetimi',
           'delegate_desc': '• Her delege kartı tıklanabilir\n• Bilgi: Konuşma istatistikleri\n• Düzenle: Ad, ülke, fotoğraf değiştir\n• Sil: Delegeyi kalıcı olarak kaldır',
           'speech_info': 'Konuşma Kontrolü',
           'speech_desc': '• Hızlı butonlar: 1, 2, 3, 5 dakika\n• Manuel: 10-600 saniye arası\n• Başlat: Sayacı çalıştırır (bip sesi)\n• Duraklat: Sayacı durdurur\n• Sıfırla: Süreyi başa alır\n• Son 10 saniyede tik-tak sesi çalar',
           'tips_title': 'İpuçları',
           'tip1': '• Pencereyi köşelerden boyutlandırabilirsiniz',
           'tip2': '• Tema değiştirmek için ☀/☾ butonunu kullanın',
           'tip3': '• TR/EN butonu ile dil değiştirin',
           'tip4': '• Konuşma sırasında kart verilebilir',
           'tip5': '• Projeksiyon ekranı otomatik açılır',
           'photo_card': 'Kart', 'photo_speech': 'Konuşma', 'photo_speaker': 'Projeksiyon', 'photo_info_tab': 'Bilgi',
           'photo_frames': 'Çerçeve Fotoğraf Ayarları',
           'sound_settings': 'Ses Ayarları', 'screen_settings': 'Ekran Ayarları',
           'vol_start': 'Başlatma Sesi', 'vol_pause': 'Durdurma Sesi', 'vol_tick': 'Tik-Tak Sesi',
           'vol_end': 'Bitiş Sesi', 'sound_enabled': 'Sesler Açık', 'test_sound': 'Test',
           'developer': 'Geliştirici', 'dev_title': 'Geliştirici Bilgileri', 'company': 'Şirket',
           'owner': 'Kurucu', 'copyright': '© 2026 Tüm Hakları Saklıdır'},
    'en': {'title': 'MUN Delegate Management', 'add': 'Add Delegate', 'delegates': 'Delegates', 'settings': 'Settings',
           'name': 'Name:', 'country': 'Country:', 'photo': 'Photo', 'no_photo': 'No Photo', 'select': 'Select',
           'save': 'Save', 'close': 'Close', 'delete': 'Delete', 'edit': 'Edit', 'speak': 'Speak',
           'info': 'Info', 'penalties': 'Penalties', 'edit_photo': 'Edit Photo', 'yellow': 'Yellow Card',
           'red': 'Red Card', 'banned': 'BANNED', 'give_y': 'Give Yellow', 'give_r': 'Give Red',
           'rem_y': 'Remove Yellow', 'rem_r': 'Remove Red', 'speech': 'Speech', 'start': 'Start',
           'pause': 'Pause', 'resume': 'Resume', 'reset': 'Reset', 'show': 'Show Screen', 'hide': 'Hide Screen',
           'quick': 'Quick:', 'manual': 'Manual:', 'min': 'min', 'sec': 'sec', 'del_banned': 'DELEGATE BANNED',
           'total': 'Total', 'speeches': 'Speeches', 'avg': 'Average', 'confirm_del': 'delete?',
           'ok': 'OK', 'warn': 'Warning', 'two_y': '2 yellow = Red', 'added': 'Added!',
           'conf_y': 'Give yellow?', 'conf_r': 'Give red?', 'conf_ry': 'Remove yellow?', 'conf_rr': 'Remove red?',
           'saved': 'Saved!', 'mod_scr': 'Moderator Screen', 'proj_scr': 'Projection', 'full': 'Fullscreen',
           'none': 'None', 'screen': 'Screen', 'sel_bg': 'Select Background', 'clear': 'Clear', 'edit_bg': 'Edit',
           'no_del': 'No delegates', 'ops': 'Operations', 'zoom': 'Zoom', 'pos': 'Position', 'rst': 'Reset',
           'no_card': 'No card!', 'can_speak': 'Can speak!', 'still_ban': 'Still banned!', 'saver': 'Screensaver',
           'preview': 'Preview', 'add_card': 'Add Card', 'rem_card': 'Remove Card', 'stats': 'Statistics',
           'help': 'Help', 'help_title': 'Help Guide', 'quick_start': 'Quick Start',
           'step1': '1. Click "Add Delegate" button to create a new delegate',
           'step2': '2. Enter the delegate\'s name and country',
           'step3': '3. Select a photo and use "Edit" to fit it in frame',
           'step4': '4. Click delegate card and select "Speak"',
           'step5': '5. Set time and click "Start" to run the timer',
           'step6': '6. Click "Show Screen" to project delegate on screen',
           'penalty_info': 'Penalty Card System',
           'yellow_info': '• Yellow Card: Given for minor violations\n• 2 yellow cards automatically become 1 red card\n• Delegate with yellow card can continue speaking',
           'red_info': '• Red Card: Given for serious violations\n• Delegate with red card is BANNED\n• Banned delegate cannot get speaking permission\n• Ban is lifted when red card is removed',
           'screen_info': 'Screen and Projection Settings',
           'screen_desc': '• Select moderator and projection screens from Settings\n• Fullscreen mode optimizes projection\n• Add GIF or image background for screensaver\n• Adjust background with zoom and position',
           'photo_info': 'Photo Editing',
           'photo_desc': '• Zoom: 5% to 500% magnification\n• X/Y Position: Move photo within frame\n• Reset: Return to default settings\n• Preview updates instantly',
           'delegate_info': 'Delegate Management',
           'delegate_desc': '• Each delegate card is clickable\n• Info: Speech statistics\n• Edit: Change name, country, photo\n• Delete: Permanently remove delegate',
           'speech_info': 'Speech Control',
           'speech_desc': '• Quick buttons: 1, 2, 3, 5 minutes\n• Manual: 10-600 seconds range\n• Start: Runs timer (beep sound)\n• Pause: Stops timer\n• Reset: Resets time\n• Tick sound plays in last 10 seconds',
           'tips_title': 'Tips',
           'tip1': '• You can resize window from corners',
           'tip2': '• Use ☀/☾ button to change theme',
           'tip3': '• Use TR/EN button to change language',
           'tip4': '• Cards can be given during speech',
           'tip5': '• Projection screen opens automatically',
           'photo_card': 'Card', 'photo_speech': 'Speech', 'photo_speaker': 'Projection', 'photo_info_tab': 'Info',
           'photo_frames': 'Frame Photo Settings',
           'sound_settings': 'Sound Settings', 'screen_settings': 'Screen Settings',
           'vol_start': 'Start Sound', 'vol_pause': 'Pause Sound', 'vol_tick': 'Tick Sound',
           'vol_end': 'End Sound', 'sound_enabled': 'Sounds Enabled', 'test_sound': 'Test',
           'developer': 'Developer', 'dev_title': 'Developer Info', 'company': 'Company',
           'owner': 'Owner', 'copyright': '© 2026 All Rights Reserved'}}
_lang = 'tr'
def L(k): return LANG.get(_lang, LANG['tr']).get(k, k)

# === TEMA ===
TH = {
    'light': {'bg': '#f5f5f5', 'bg2': '#fff', 'bg3': '#e8e8e8', 'txt': '#222', 'txt2': '#777',
              'acc': '#1976D2', 'acc2': '#1565C0', 'ok': '#43A047', 'wrn': '#FB8C00', 'err': '#E53935', 'brd': '#ddd', 'btn': '#fff'},
    'dark': {'bg': '#1a1a2e', 'bg2': '#16213e', 'bg3': '#0f3460', 'txt': '#fff', 'txt2': '#999',
             'acc': '#00bcd4', 'acc2': '#00838f', 'ok': '#00e676', 'wrn': '#ffab00', 'err': '#ff5252', 'brd': '#333', 'btn': '#000'}
}
_th = 'dark'
def T(): return TH.get(_th, TH['dark'])

def CSS():
    t = T()
    return f"""
        * {{ font-family: 'Segoe UI', Arial; }}
        QDialog, QMainWindow {{ background: {t['bg']}; }}
        QLabel {{ color: {t['txt']}; background: transparent; }}
        QLineEdit, QSpinBox, QComboBox {{ background: {t['bg3']}; color: {t['txt']}; border: 1px solid {t['brd']}; border-radius: 6px; padding: 8px; }}
        QPushButton {{ background: {t['acc']}; color: {t['btn']}; border: none; border-radius: 6px; padding: 10px 16px; font-weight: 500; }}
        QPushButton:hover {{ background: {t['acc2']}; }}
        QPushButton:disabled {{ background: {t['bg3']}; color: {t['txt2']}; }}
        QGroupBox {{ border: 1px solid {t['brd']}; border-radius: 6px; margin-top: 10px; padding-top: 8px; background: {t['bg2']}; }}
        QGroupBox::title {{ color: {t['acc']}; padding: 0 6px; }}
        QScrollArea {{ border: none; background: {t['bg']}; }}
        QSlider::groove:horizontal {{ height: 6px; background: {t['bg3']}; border-radius: 3px; }}
        QSlider::handle:horizontal {{ background: {t['acc']}; width: 16px; margin: -5px 0; border-radius: 8px; }}
        QSlider::sub-page:horizontal {{ background: {t['acc']}; border-radius: 3px; }}
        QCheckBox {{ color: {t['txt']}; }}
        QTabWidget::pane {{ background: {t['bg2']}; border: 1px solid {t['brd']}; border-radius: 6px; }}
        QTabBar::tab {{ background: {t['bg3']}; color: {t['txt']}; padding: 8px 16px; border-top-left-radius: 6px; border-top-right-radius: 6px; }}
        QTabBar::tab:selected {{ background: {t['acc']}; color: {t['btn']}; }}
    """

REF_SIZE = 180

def circ_px(px, sz, sc=1.0, ox=0, oy=0):
    if px.isNull(): return QPixmap()
    ratio = sz / REF_SIZE
    scaled_ox, scaled_oy = ox * ratio, oy * ratio
    sw, sh = max(1, int(px.width() * sc)), max(1, int(px.height() * sc))
    scaled = px.scaled(sw, sh, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
    cx = (scaled.width() - sz) // 2 - int(scaled_ox)
    cy = (scaled.height() - sz) // 2 - int(scaled_oy)
    cx, cy = max(0, min(cx, max(0, scaled.width() - sz))), max(0, min(cy, max(0, scaled.height() - sz)))
    crop_w, crop_h = min(sz, scaled.width()), min(sz, scaled.height())
    cropped = scaled.copy(cx, cy, crop_w, crop_h)
    out = QPixmap(sz, sz)
    out.fill(Qt.transparent)
    p = QPainter(out)
    p.setRenderHint(QPainter.Antialiasing)
    path = QPainterPath()
    path.addEllipse(0, 0, sz, sz)
    p.setClipPath(path)
    p.drawPixmap((sz - crop_w) // 2, (sz - crop_h) // 2, cropped)
    p.end()
    return out

class SpeakerWin(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.setStyleSheet("background: #000;")
        # İkon ayarla - EXE ve normal mod için
        if getattr(sys, 'frozen', False): base = sys._MEIPASS
        else: base = os.path.dirname(os.path.abspath(__file__))
        ico = os.path.join(base, 'mun.ico')
        if not os.path.exists(ico): ico = os.path.join(os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else __file__), 'mun.ico')
        if os.path.exists(ico): self.setWindowIcon(QIcon(ico))
        self.data = None
        self.on = False
        self.anims = []
        self.bg = QLabel(self)
        self.movie = None
        self.bg_path = ''
        self.bg_sc = 1.0
        self.bg_x = self.bg_y = 0
        self.box = QWidget(self)
        self.box.setStyleSheet("background: transparent;")
        lay = QVBoxLayout(self.box)
        lay.setAlignment(Qt.AlignCenter)
        lay.setSpacing(12)
        self.photo = QLabel()
        self.photo.setAlignment(Qt.AlignCenter)
        self.ph_fx = QGraphicsOpacityEffect(self.photo)
        self.photo.setGraphicsEffect(self.ph_fx)
        self.ph_fx.setOpacity(0)
        lay.addWidget(self.photo, 0, Qt.AlignCenter)
        self.name = QLabel()
        self.name.setAlignment(Qt.AlignCenter)
        self.name.setStyleSheet("color: #ffffff;")
        self.nm_fx = QGraphicsOpacityEffect(self.name)
        self.name.setGraphicsEffect(self.nm_fx)
        self.nm_fx.setOpacity(0)
        lay.addWidget(self.name)
        self.country = QLabel()
        self.country.setAlignment(Qt.AlignCenter)
        self.country.setStyleSheet("color: #00bcd4;")
        self.ct_fx = QGraphicsOpacityEffect(self.country)
        self.country.setGraphicsEffect(self.ct_fx)
        self.ct_fx.setOpacity(0)
        lay.addWidget(self.country)
        self.time = QLabel("00:00")
        self.time.setAlignment(Qt.AlignCenter)
        self.time.setStyleSheet("color: #ffab00;")
        self.tm_fx = QGraphicsOpacityEffect(self.time)
        self.time.setGraphicsEffect(self.tm_fx)
        self.tm_fx.setOpacity(0)
        lay.addWidget(self.time)

    def set_bg(self, path, sc=1.0, x=0, y=0):
        self.bg_path, self.bg_sc, self.bg_x, self.bg_y = path, sc, x, y
        if self.movie: self.movie.stop(); self.movie = None
        if not path or not os.path.exists(path):
            self.bg.clear(); self.bg.setStyleSheet("background: #000;"); return
        if path.lower().endswith('.gif'):
            self.movie = QMovie(path)
            self.movie.frameChanged.connect(self._gif)
            self.movie.start()
        else: self._upd_bg()

    def _gif(self):
        if self.movie and not self.on: self.bg.setPixmap(self._scale_bg(self.movie.currentPixmap()))

    def _upd_bg(self):
        if self.bg_path and os.path.exists(self.bg_path) and not self.bg_path.lower().endswith('.gif'):
            self.bg.setPixmap(self._scale_bg(QPixmap(self.bg_path)))

    def _scale_bg(self, px):
        if px.isNull(): return px
        sw, sh = max(1, int(px.width() * self.bg_sc)), max(1, int(px.height() * self.bg_sc))
        scaled = px.scaled(sw, sh, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
        w, h = max(1, self.width()), max(1, self.height())
        cx = max(0, min((scaled.width() - w) // 2 - self.bg_x, scaled.width() - w))
        cy = max(0, min((scaled.height() - h) // 2 - self.bg_y, scaled.height() - h))
        return scaled.copy(int(cx), int(cy), min(w, scaled.width()), min(h, scaled.height()))

    def show_del(self, d, ts):
        self.data, self.on = d, True
        self.bg.clear(); self.bg.setStyleSheet("background: #000;")
        if self.movie: self.movie.stop()
        banned = d.get('red_cards', 0) > 0
        h = self.height()
        ps = min(int(h * 0.32), 400)
        if d.get('photo') and os.path.exists(d['photo']):
            px = QPixmap(d['photo'])
            self.photo.setPixmap(circ_px(px, ps, d.get('photo_speaker_scale', d.get('photo_scale', 1.0)), d.get('photo_speaker_x', d.get('photo_offset_x', 0)), d.get('photo_speaker_y', d.get('photo_offset_y', 0))))
            bc = '#ff5252' if banned else '#00bcd4'
            self.photo.setStyleSheet(f"border: 4px solid {bc}; border-radius: {ps//2}px;")
        else:
            self.photo.clear(); self.photo.setText(L('no_photo'))
            self.photo.setStyleSheet(f"color: #666; font-size: 18px; border: 4px solid #333; border-radius: {ps//2}px;")
        self.photo.setFixedSize(ps, ps)
        ns, cs, ts_size = max(int(h * 0.05), 28), max(int(h * 0.03), 18), max(int(h * 0.09), 52)
        self.name.setText(d['name']); self.name.setFont(QFont('Arial', ns, QFont.Bold)); self.name.setStyleSheet("color: #ffffff;")
        self.country.setText(d['country']); self.country.setFont(QFont('Arial', cs)); self.country.setStyleSheet("color: #00bcd4;")
        if banned: self.time.setText(L('banned')); self.time.setStyleSheet("color: #ff5252;")
        else: self.time.setText(ts); self._time_col(ts)
        self.time.setFont(QFont('Arial', ts_size, QFont.Bold))
        self._fade_in()

    def _time_col(self, ts):
        try: p = ts.split(':'); s = int(p[0]) * 60 + int(p[1]); self.time.setStyleSheet(f"color: {'#ff5252' if s <= 10 else '#ffab00'};")
        except: pass

    def upd_time(self, ts):
        if self.on and self.data and self.data.get('red_cards', 0) == 0: self.time.setText(ts); self._time_col(ts)

    def hide_del(self): self._fade_out(self._restore)

    def _restore(self):
        self.on, self.data = False, None
        if self.bg_path and os.path.exists(self.bg_path):
            if self.bg_path.lower().endswith('.gif') and self.movie: self.bg.setStyleSheet("background: transparent;"); self.movie.start()
            else: self._upd_bg()
        else: self.bg.setStyleSheet("background: #000;")

    def _fade_in(self):
        for a in self.anims: a.stop()
        self.anims.clear()
        fxs = [self.ph_fx, self.nm_fx, self.ct_fx, self.tm_fx]
        for i, fx in enumerate(fxs):
            fx.setOpacity(0); a = QPropertyAnimation(fx, b"opacity"); a.setDuration(250); a.setStartValue(0.0); a.setEndValue(1.0)
            a.setEasingCurve(QEasingCurve.OutCubic); QTimer.singleShot(i * 60, a.start); self.anims.append(a)

    def _fade_out(self, cb=None):
        for a in self.anims: a.stop()
        self.anims.clear(); g = QParallelAnimationGroup(self)
        for fx in [self.ph_fx, self.nm_fx, self.ct_fx, self.tm_fx]:
            a = QPropertyAnimation(fx, b"opacity"); a.setDuration(150); a.setStartValue(fx.opacity()); a.setEndValue(0.0); g.addAnimation(a)
        if cb: g.finished.connect(cb)
        g.start(); self.anims.append(g)

    def resizeEvent(self, e):
        super().resizeEvent(e)
        self.bg.setGeometry(0, 0, self.width(), self.height())
        self.box.setGeometry(0, 0, self.width(), self.height())
        if not self.on and self.bg_path and not self.bg_path.lower().endswith('.gif'): self._upd_bg()

class HelpDlg(QDialog):
    def __init__(self, p=None):
        super().__init__(p)
        self.setWindowTitle(L('help_title')); self.setMinimumSize(580, 500); self.setStyleSheet(CSS())
        t = T(); lay = QVBoxLayout(); tabs = QTabWidget()
        
        # Sekme 1: Hızlı Başlangıç
        tab1 = QWidget(); t1l = QVBoxLayout(); t1l.setContentsMargins(15, 15, 15, 15)
        title1 = QLabel(f"<h2 style='color:{t['acc']}'>{L('quick_start')}</h2>"); title1.setTextFormat(Qt.RichText); t1l.addWidget(title1)
        for step in ['step1', 'step2', 'step3', 'step4', 'step5', 'step6']:
            lbl = QLabel(f"<p style='margin:8px 0;'>{L(step)}</p>"); lbl.setTextFormat(Qt.RichText); lbl.setWordWrap(True); t1l.addWidget(lbl)
        t1l.addStretch(); tab1.setLayout(t1l); tabs.addTab(tab1, L('quick_start'))
        
        # Sekme 2: Delege Yönetimi
        tab2 = QWidget(); t2l = QVBoxLayout(); t2l.setContentsMargins(15, 15, 15, 15)
        title2 = QLabel(f"<h2 style='color:{t['acc']}'>{L('delegate_info')}</h2>"); title2.setTextFormat(Qt.RichText); t2l.addWidget(title2)
        d_desc = QLabel(L('delegate_desc')); d_desc.setWordWrap(True); d_desc.setStyleSheet("line-height: 1.6;"); t2l.addWidget(d_desc)
        title2b = QLabel(f"<h3 style='color:{t['acc']}; margin-top:15px;'>{L('photo_info')}</h3>"); title2b.setTextFormat(Qt.RichText); t2l.addWidget(title2b)
        p_desc = QLabel(L('photo_desc')); p_desc.setWordWrap(True); p_desc.setStyleSheet("line-height: 1.6;"); t2l.addWidget(p_desc)
        t2l.addStretch(); tab2.setLayout(t2l); tabs.addTab(tab2, L('delegates'))
        
        # Sekme 3: Konuşma Kontrolü
        tab3 = QWidget(); t3l = QVBoxLayout(); t3l.setContentsMargins(15, 15, 15, 15)
        title3 = QLabel(f"<h2 style='color:{t['acc']}'>{L('speech_info')}</h2>"); title3.setTextFormat(Qt.RichText); t3l.addWidget(title3)
        s_desc = QLabel(L('speech_desc')); s_desc.setWordWrap(True); s_desc.setStyleSheet("line-height: 1.6;"); t3l.addWidget(s_desc)
        t3l.addStretch(); tab3.setLayout(t3l); tabs.addTab(tab3, L('speech'))
        
        # Sekme 4: Ceza Sistemi
        tab4 = QWidget(); t4l = QVBoxLayout(); t4l.setContentsMargins(15, 15, 15, 15)
        title4 = QLabel(f"<h2 style='color:{t['acc']}'>{L('penalty_info')}</h2>"); title4.setTextFormat(Qt.RichText); t4l.addWidget(title4)
        ylbl = QLabel(f"<p style='color:#ffc107; font-weight:bold; font-size:14px;'>{L('yellow')}</p>"); ylbl.setTextFormat(Qt.RichText); t4l.addWidget(ylbl)
        y_desc = QLabel(L('yellow_info')); y_desc.setWordWrap(True); y_desc.setStyleSheet("line-height: 1.6; margin-bottom: 15px;"); t4l.addWidget(y_desc)
        rlbl = QLabel(f"<p style='color:#f44336; font-weight:bold; font-size:14px;'>{L('red')}</p>"); rlbl.setTextFormat(Qt.RichText); t4l.addWidget(rlbl)
        r_desc = QLabel(L('red_info')); r_desc.setWordWrap(True); r_desc.setStyleSheet("line-height: 1.6;"); t4l.addWidget(r_desc)
        t4l.addStretch(); tab4.setLayout(t4l); tabs.addTab(tab4, L('penalties'))
        
        # Sekme 5: Ekran Ayarları
        tab5 = QWidget(); t5l = QVBoxLayout(); t5l.setContentsMargins(15, 15, 15, 15)
        title5 = QLabel(f"<h2 style='color:{t['acc']}'>{L('screen_info')}</h2>"); title5.setTextFormat(Qt.RichText); t5l.addWidget(title5)
        sc_desc = QLabel(L('screen_desc')); sc_desc.setWordWrap(True); sc_desc.setStyleSheet("line-height: 1.6;"); t5l.addWidget(sc_desc)
        t5l.addStretch(); tab5.setLayout(t5l); tabs.addTab(tab5, L('settings'))
        
        # Sekme 6: İpuçları
        tab6 = QWidget(); t6l = QVBoxLayout(); t6l.setContentsMargins(15, 15, 15, 15)
        title6 = QLabel(f"<h2 style='color:{t['acc']}'>{L('tips_title')}</h2>"); title6.setTextFormat(Qt.RichText); t6l.addWidget(title6)
        for tip in ['tip1', 'tip2', 'tip3', 'tip4', 'tip5']:
            tlbl = QLabel(f"<p style='margin:6px 0;'>{L(tip)}</p>"); tlbl.setTextFormat(Qt.RichText); tlbl.setWordWrap(True); t6l.addWidget(tlbl)
        t6l.addStretch(); tab6.setLayout(t6l); tabs.addTab(tab6, L('tips_title'))
        
        lay.addWidget(tabs)
        cb = QPushButton(L('close')); cb.setMinimumHeight(44); cb.clicked.connect(self.accept); lay.addWidget(cb, 0, Qt.AlignCenter)
        self.setLayout(lay)

class DevDlg(QDialog):
    def __init__(self, p=None):
        super().__init__(p)
        self.setWindowTitle(L('dev_title'))
        self.setFixedSize(420, 380)
        self.setStyleSheet(CSS())
        t = T()
        
        lay = QVBoxLayout()
        lay.setSpacing(15)
        lay.setContentsMargins(30, 25, 30, 20)
        
        # Logo/Başlık
        title = QLabel("SoftyCode")
        title.setFont(QFont('Arial', 26, QFont.Bold))
        title.setStyleSheet(f"color: {t['acc']}; background: transparent;")
        title.setAlignment(Qt.AlignCenter)
        lay.addWidget(title)
        
        # Made by
        made = QLabel("Made by SoftyCode")
        made.setFont(QFont('Arial', 11))
        made.setStyleSheet(f"color: {t['txt2']}; background: transparent;")
        made.setAlignment(Qt.AlignCenter)
        lay.addWidget(made)
        
        lay.addSpacing(10)
        
        # Bilgiler kutusu
        info_box = QGroupBox()
        info_box.setStyleSheet(f"""
            QGroupBox {{
                background: {t['bg2']};
                border: 1px solid {t['brd']};
                border-radius: 10px;
                margin-top: 5px;
                padding: 15px;
            }}
        """)
        info_lay = QVBoxLayout(info_box)
        info_lay.setSpacing(15)
        info_lay.setContentsMargins(20, 20, 20, 20)
        
        # Şirket
        comp_lbl = QLabel(f"🏢  {L('company')}: SoftyCode")
        comp_lbl.setFont(QFont('Arial', 12))
        comp_lbl.setStyleSheet(f"color: {t['txt']}; background: transparent;")
        info_lay.addWidget(comp_lbl)
        
        # Sahip
        owner_lbl = QLabel(f"👤  {L('owner')}: Ebubekir Akçay")
        owner_lbl.setFont(QFont('Arial', 12))
        owner_lbl.setStyleSheet(f"color: {t['txt']}; background: transparent;")
        info_lay.addWidget(owner_lbl)
        
        lay.addWidget(info_box)
        
        lay.addSpacing(5)
        
        # Alt kısım - LinkedIn ve Copyright
        bottom = QHBoxLayout()
        bottom.setContentsMargins(0, 0, 0, 0)
        
        # LinkedIn butonu (sol) - tıklanınca tarayıcı açar
        linkedin_btn = QPushButton("🔗 LinkedIn")
        linkedin_btn.setStyleSheet(f"""
            QPushButton {{
                background: #0077b5;
                color: white;
                border: none;
                border-radius: 6px;
                padding: 8px 16px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background: #005582;
            }}
        """)
        linkedin_btn.setCursor(Qt.PointingHandCursor)
        linkedin_btn.clicked.connect(lambda: QDesktopServices.openUrl(QUrl("https://www.linkedin.com/in/ebubekirakcay/")))
        bottom.addWidget(linkedin_btn)
        
        bottom.addStretch()
        
        # Copyright (sağ)
        copy_lbl = QLabel(L('copyright'))
        copy_lbl.setFont(QFont('Arial', 10))
        copy_lbl.setStyleSheet(f"color: {t['txt2']}; background: transparent;")
        bottom.addWidget(copy_lbl)
        
        lay.addLayout(bottom)
        
        lay.addSpacing(10)
        
        # Kapat butonu
        cb = QPushButton(L('close'))
        cb.setMinimumHeight(44)
        cb.clicked.connect(self.accept)
        lay.addWidget(cb)
        
        self.setLayout(lay)

class PhotoEdit(QDialog):
    def __init__(self, p, path, sc, ox, oy):
        super().__init__(p); self.path, self.sc, self.ox, self.oy = path, sc, ox, oy
        self.setWindowTitle(L('edit_photo')); self.setModal(True); self.setFixedSize(400, 480); self.setStyleSheet(CSS())
        lay = QVBoxLayout()
        self.prev = QLabel(); self.prev.setFixedSize(REF_SIZE, REF_SIZE); self.prev.setAlignment(Qt.AlignCenter)
        self.prev.setStyleSheet(f"border: 3px solid {T()['acc']}; border-radius: {REF_SIZE//2}px;"); lay.addWidget(self.prev, 0, Qt.AlignCenter)
        zg = QGroupBox(L('zoom')); zl = QHBoxLayout()
        self.zs = QSlider(Qt.Horizontal); self.zs.setRange(5, 500); self.zs.setValue(int(sc * 100)); self.zs.valueChanged.connect(self._upd); zl.addWidget(self.zs)
        self.zv = QLabel(f"{int(sc*100)}%"); self.zv.setMinimumWidth(50); zl.addWidget(self.zv); zg.setLayout(zl); lay.addWidget(zg)
        pg = QGroupBox(L('pos')); pl = QVBoxLayout()
        xl = QHBoxLayout(); xl.addWidget(QLabel("X:"))
        self.xs = QSlider(Qt.Horizontal); self.xs.setRange(-400, 400); self.xs.setValue(int(ox)); self.xs.valueChanged.connect(self._upd); xl.addWidget(self.xs); pl.addLayout(xl)
        yl = QHBoxLayout(); yl.addWidget(QLabel("Y:"))
        self.ys = QSlider(Qt.Horizontal); self.ys.setRange(-400, 400); self.ys.setValue(int(oy)); self.ys.valueChanged.connect(self._upd); yl.addWidget(self.ys); pl.addLayout(yl)
        pg.setLayout(pl); lay.addWidget(pg)
        bl = QHBoxLayout()
        rb = QPushButton(L('rst')); rb.setMinimumHeight(44); rb.clicked.connect(lambda: (self.zs.setValue(100), self.xs.setValue(0), self.ys.setValue(0)))
        sb = QPushButton(L('save')); sb.setMinimumHeight(44); sb.clicked.connect(self.accept)
        cb = QPushButton(L('close')); cb.setMinimumHeight(44); cb.clicked.connect(self.reject)
        bl.addWidget(rb); bl.addWidget(sb); bl.addWidget(cb); lay.addLayout(bl)
        self.setLayout(lay); self._upd()

    def _upd(self):
        self.sc, self.ox, self.oy = self.zs.value() / 100.0, self.xs.value(), self.ys.value()
        self.zv.setText(f"{int(self.sc*100)}%")
        if os.path.exists(self.path): self.prev.setPixmap(circ_px(QPixmap(self.path), REF_SIZE, self.sc, self.ox, self.oy))

    def vals(self): return self.sc, self.ox, self.oy

class MultiPhotoEdit(QDialog):
    """4 farklı çerçeve için fotoğraf düzenleme - gerçek pencere önizlemeleri"""
    def __init__(self, p, d):
        super().__init__(p)
        self.d = d
        self.path = d.get('photo', '')
        self.setWindowTitle(L('photo_frames'))
        self.setModal(True)
        self.setFixedSize(480, 580)
        self.setStyleSheet(CSS())
        
        lay = QVBoxLayout()
        tabs = QTabWidget()
        
        # 4 sekme için değerler
        self.frames = {
            'card': {'sc': d.get('photo_scale', 1.0), 'x': d.get('photo_offset_x', 0), 'y': d.get('photo_offset_y', 0)},
            'speech': {'sc': d.get('photo_speech_scale', d.get('photo_scale', 1.0)), 'x': d.get('photo_speech_x', d.get('photo_offset_x', 0)), 'y': d.get('photo_speech_y', d.get('photo_offset_y', 0))},
            'speaker': {'sc': d.get('photo_speaker_scale', d.get('photo_scale', 1.0)), 'x': d.get('photo_speaker_x', d.get('photo_offset_x', 0)), 'y': d.get('photo_speaker_y', d.get('photo_offset_y', 0))},
            'info': {'sc': d.get('photo_info_scale', d.get('photo_scale', 1.0)), 'x': d.get('photo_info_x', d.get('photo_offset_x', 0)), 'y': d.get('photo_info_y', d.get('photo_offset_y', 0))}
        }
        self.widgets = {}
        
        # Sekme 1: Kart (DelW benzeri)
        tab1 = self._create_card_tab()
        tabs.addTab(tab1, L('photo_card'))
        
        # Sekme 2: Konuşma (SpeechDlg benzeri)
        tab2 = self._create_speech_tab()
        tabs.addTab(tab2, L('photo_speech'))
        
        # Sekme 3: Projeksiyon (SpeakerWin benzeri)
        tab3 = self._create_speaker_tab()
        tabs.addTab(tab3, L('photo_speaker'))
        
        # Sekme 4: Bilgi (InfoDlg benzeri)
        tab4 = self._create_info_tab()
        tabs.addTab(tab4, L('photo_info_tab'))
        
        lay.addWidget(tabs)
        
        bl = QHBoxLayout()
        sb = QPushButton(L('save'))
        sb.setMinimumHeight(44)
        sb.clicked.connect(self.accept)
        cb = QPushButton(L('close'))
        cb.setMinimumHeight(44)
        cb.clicked.connect(self.reject)
        bl.addWidget(sb)
        bl.addWidget(cb)
        lay.addLayout(bl)
        
        self.setLayout(lay)
    
    def _create_card_tab(self):
        """Delege kartı önizlemesi"""
        tab = QWidget()
        tl = QVBoxLayout()
        tl.setContentsMargins(10, 10, 10, 10)
        t = T()
        
        # Kart önizleme - DelW benzeri
        card = QWidget()
        card.setFixedSize(160, 200)
        card.setStyleSheet(f"background: {t['bg2']}; border: 1px solid {t['brd']}; border-radius: 8px;")
        cl = QVBoxLayout(card)
        cl.setAlignment(Qt.AlignCenter)
        cl.setSpacing(4)
        
        ps = 85
        photo = QLabel()
        photo.setFixedSize(ps, ps)
        photo.setAlignment(Qt.AlignCenter)
        photo.setStyleSheet(f"border: 3px solid {t['acc']}; border-radius: {ps//2}px;")
        cl.addWidget(photo, 0, Qt.AlignCenter)
        
        nm = QLabel(self.d.get('name', ''))
        nm.setAlignment(Qt.AlignCenter)
        nm.setFont(QFont('Arial', 10, QFont.Bold))
        nm.setStyleSheet(f"color: {t['txt']}; border: none;")
        cl.addWidget(nm)
        
        ct = QLabel(self.d.get('country', ''))
        ct.setAlignment(Qt.AlignCenter)
        ct.setFont(QFont('Arial', 8))
        ct.setStyleSheet(f"color: {t['txt2']}; border: none;")
        cl.addWidget(ct)
        
        tl.addWidget(card, 0, Qt.AlignCenter)
        
        self.widgets['card'] = {'photo': photo, 'size': ps - 6}
        self._add_controls(tl, 'card')
        
        tab.setLayout(tl)
        self._upd('card')
        return tab
    
    def _create_speech_tab(self):
        """Konuşma kontrolü önizlemesi"""
        tab = QWidget()
        tl = QVBoxLayout()
        tl.setContentsMargins(10, 10, 10, 10)
        t = T()
        
        # Speech dialog benzeri
        speech = QWidget()
        speech.setFixedSize(340, 100)
        speech.setStyleSheet(f"background: {t['bg2']}; border: 1px solid {t['brd']}; border-radius: 8px;")
        sl = QHBoxLayout(speech)
        sl.setContentsMargins(15, 15, 15, 15)
        
        photo = QLabel()
        photo.setFixedSize(60, 60)
        photo.setAlignment(Qt.AlignCenter)
        photo.setStyleSheet(f"border: 2px solid {t['acc']}; border-radius: 30px;")
        sl.addWidget(photo)
        
        il = QVBoxLayout()
        nm = QLabel(self.d.get('name', ''))
        nm.setFont(QFont('Arial', 12, QFont.Bold))
        nm.setStyleSheet(f"color: {t['acc']}; border: none;")
        ct = QLabel(self.d.get('country', ''))
        ct.setFont(QFont('Arial', 10))
        ct.setStyleSheet(f"color: {t['txt']}; border: none;")
        il.addWidget(nm)
        il.addWidget(ct)
        sl.addLayout(il)
        sl.addStretch()
        
        tl.addWidget(speech, 0, Qt.AlignCenter)
        
        self.widgets['speech'] = {'photo': photo, 'size': 54}
        self._add_controls(tl, 'speech')
        
        tab.setLayout(tl)
        self._upd('speech')
        return tab
    
    def _create_speaker_tab(self):
        """Projeksiyon ekranı önizlemesi"""
        tab = QWidget()
        tl = QVBoxLayout()
        tl.setContentsMargins(10, 10, 10, 10)
        
        # Speaker window benzeri (küçültülmüş)
        speaker = QWidget()
        speaker.setFixedSize(380, 220)
        speaker.setStyleSheet("background: #000; border-radius: 8px;")
        spk_l = QVBoxLayout(speaker)
        spk_l.setAlignment(Qt.AlignCenter)
        spk_l.setSpacing(8)
        
        photo = QLabel()
        photo.setFixedSize(100, 100)
        photo.setAlignment(Qt.AlignCenter)
        bc = '#00bcd4'
        photo.setStyleSheet(f"border: 3px solid {bc}; border-radius: 50px;")
        spk_l.addWidget(photo, 0, Qt.AlignCenter)
        
        nm = QLabel(self.d.get('name', ''))
        nm.setAlignment(Qt.AlignCenter)
        nm.setFont(QFont('Arial', 14, QFont.Bold))
        nm.setStyleSheet("color: #ffffff;")
        spk_l.addWidget(nm)
        
        ct = QLabel(self.d.get('country', ''))
        ct.setAlignment(Qt.AlignCenter)
        ct.setFont(QFont('Arial', 10))
        ct.setStyleSheet("color: #00bcd4;")
        spk_l.addWidget(ct)
        
        tm = QLabel("01:00")
        tm.setAlignment(Qt.AlignCenter)
        tm.setFont(QFont('Arial', 22, QFont.Bold))
        tm.setStyleSheet("color: #ffab00;")
        spk_l.addWidget(tm)
        
        tl.addWidget(speaker, 0, Qt.AlignCenter)
        
        self.widgets['speaker'] = {'photo': photo, 'size': 94}
        self._add_controls(tl, 'speaker')
        
        tab.setLayout(tl)
        self._upd('speaker')
        return tab
    
    def _create_info_tab(self):
        """Bilgi dialogu önizlemesi"""
        tab = QWidget()
        tl = QVBoxLayout()
        tl.setContentsMargins(10, 10, 10, 10)
        t = T()
        
        # Info dialog benzeri
        info = QWidget()
        info.setFixedSize(300, 180)
        info.setStyleSheet(f"background: {t['bg2']}; border: 1px solid {t['brd']}; border-radius: 8px;")
        inf_l = QVBoxLayout(info)
        inf_l.setContentsMargins(15, 15, 15, 15)
        
        top = QHBoxLayout()
        photo = QLabel()
        photo.setFixedSize(70, 70)
        photo.setAlignment(Qt.AlignCenter)
        photo.setStyleSheet(f"border: 2px solid {t['acc']}; border-radius: 35px;")
        top.addWidget(photo)
        
        il = QVBoxLayout()
        nm = QLabel(self.d.get('name', ''))
        nm.setFont(QFont('Arial', 11, QFont.Bold))
        nm.setStyleSheet(f"color: {t['acc']}; border: none;")
        ct = QLabel(self.d.get('country', ''))
        ct.setStyleSheet(f"color: {t['txt']}; border: none;")
        il.addWidget(nm)
        il.addWidget(ct)
        top.addLayout(il)
        top.addStretch()
        inf_l.addLayout(top)
        
        # İstatistikler
        sc = self.d.get('speech_count', 0)
        tt = self.d.get('total_speech_time', 0)
        stats = QLabel(f"{L('speeches')}: {sc}  |  {L('total')}: {tt//60:02d}:{tt%60:02d}")
        stats.setStyleSheet(f"color: {t['txt2']}; border: none; margin-top: 10px;")
        inf_l.addWidget(stats)
        
        # Kartlar
        y, r = self.d.get('yellow_cards', 0), self.d.get('red_cards', 0)
        cards_l = QHBoxLayout()
        yl = QLabel(f" {y} ")
        yl.setFont(QFont('Arial', 12, QFont.Bold))
        yl.setStyleSheet("background: #ffc107; color: #000; padding: 4px 10px; border-radius: 4px;")
        rl = QLabel(f" {r} ")
        rl.setFont(QFont('Arial', 12, QFont.Bold))
        rl.setStyleSheet("background: #f44336; color: #fff; padding: 4px 10px; border-radius: 4px;")
        cards_l.addWidget(yl)
        cards_l.addWidget(rl)
        cards_l.addStretch()
        inf_l.addLayout(cards_l)
        
        tl.addWidget(info, 0, Qt.AlignCenter)
        
        self.widgets['info'] = {'photo': photo, 'size': 64}
        self._add_controls(tl, 'info')
        
        tab.setLayout(tl)
        self._upd('info')
        return tab
    
    def _add_controls(self, layout, key):
        """Zoom ve konum kontrolleri ekle"""
        t = T()
        
        ctrl = QWidget()
        ctrl.setStyleSheet(f"background: {t['bg3']}; border-radius: 6px;")
        ctrl_l = QVBoxLayout(ctrl)
        ctrl_l.setContentsMargins(10, 10, 10, 10)
        ctrl_l.setSpacing(6)
        
        zl = QHBoxLayout()
        zl.addWidget(QLabel(L('zoom')))
        zs = QSlider(Qt.Horizontal)
        zs.setRange(5, 500)
        zs.setValue(int(self.frames[key]['sc'] * 100))
        zl.addWidget(zs)
        zv = QLabel(f"{int(self.frames[key]['sc']*100)}%")
        zv.setMinimumWidth(45)
        zl.addWidget(zv)
        ctrl_l.addLayout(zl)
        
        xl = QHBoxLayout()
        xl.addWidget(QLabel("X:"))
        xs = QSlider(Qt.Horizontal)
        xs.setRange(-400, 400)
        xs.setValue(int(self.frames[key]['x']))
        xl.addWidget(xs)
        ctrl_l.addLayout(xl)
        
        yl = QHBoxLayout()
        yl.addWidget(QLabel("Y:"))
        ys = QSlider(Qt.Horizontal)
        ys.setRange(-400, 400)
        ys.setValue(int(self.frames[key]['y']))
        yl.addWidget(ys)
        ctrl_l.addLayout(yl)
        
        rb = QPushButton(L('rst'))
        rb.setMinimumHeight(32)
        rb.clicked.connect(lambda _, k=key: self._reset(k))
        ctrl_l.addWidget(rb)
        
        layout.addWidget(ctrl)
        
        self.widgets[key]['zs'] = zs
        self.widgets[key]['zv'] = zv
        self.widgets[key]['xs'] = xs
        self.widgets[key]['ys'] = ys
        
        zs.valueChanged.connect(lambda _, k=key: self._upd(k))
        xs.valueChanged.connect(lambda _, k=key: self._upd(k))
        ys.valueChanged.connect(lambda _, k=key: self._upd(k))
    
    def _upd(self, key):
        w = self.widgets[key]
        sc = w['zs'].value() / 100.0
        ox = w['xs'].value()
        oy = w['ys'].value()
        self.frames[key] = {'sc': sc, 'x': ox, 'y': oy}
        w['zv'].setText(f"{int(sc*100)}%")
        if os.path.exists(self.path):
            w['photo'].setPixmap(circ_px(QPixmap(self.path), w['size'], sc, ox, oy))
    
    def _reset(self, key):
        w = self.widgets[key]
        w['zs'].setValue(100)
        w['xs'].setValue(0)
        w['ys'].setValue(0)
    
    def apply(self):
        self.d['photo_scale'] = self.frames['card']['sc']
        self.d['photo_offset_x'] = self.frames['card']['x']
        self.d['photo_offset_y'] = self.frames['card']['y']
        self.d['photo_speech_scale'] = self.frames['speech']['sc']
        self.d['photo_speech_x'] = self.frames['speech']['x']
        self.d['photo_speech_y'] = self.frames['speech']['y']
        self.d['photo_speaker_scale'] = self.frames['speaker']['sc']
        self.d['photo_speaker_x'] = self.frames['speaker']['x']
        self.d['photo_speaker_y'] = self.frames['speaker']['y']
        self.d['photo_info_scale'] = self.frames['info']['sc']
        self.d['photo_info_x'] = self.frames['info']['x']
        self.d['photo_info_y'] = self.frames['info']['y']

class BgEdit(QDialog):
    def __init__(self, p, path, sc, x, y, live=None):
        super().__init__(p); self.path, self.sc, self.x, self.y, self.live = path, sc, x, y, live
        self.setWindowTitle(L('edit_bg')); self.setModal(True); self.setFixedSize(500, 440); self.setStyleSheet(CSS())
        lay = QVBoxLayout()
        self.prev = QLabel(); self.prev.setFixedSize(440, 248); self.prev.setAlignment(Qt.AlignCenter)
        self.prev.setStyleSheet(f"border: 2px solid {T()['acc']}; background: #000;"); lay.addWidget(self.prev, 0, Qt.AlignCenter)
        zl = QHBoxLayout(); zl.addWidget(QLabel(L('zoom')))
        self.zs = QSlider(Qt.Horizontal); self.zs.setRange(10, 400); self.zs.setValue(int(sc * 100)); self.zs.valueChanged.connect(self._upd); zl.addWidget(self.zs)
        self.zv = QLabel(f"{int(sc*100)}%"); zl.addWidget(self.zv); lay.addLayout(zl)
        xl = QHBoxLayout(); xl.addWidget(QLabel("X:"))
        self.xs = QSlider(Qt.Horizontal); self.xs.setRange(-2000, 2000); self.xs.setValue(int(x)); self.xs.valueChanged.connect(self._upd); xl.addWidget(self.xs); lay.addLayout(xl)
        yl = QHBoxLayout(); yl.addWidget(QLabel("Y:"))
        self.ys = QSlider(Qt.Horizontal); self.ys.setRange(-2000, 2000); self.ys.setValue(int(y)); self.ys.valueChanged.connect(self._upd); yl.addWidget(self.ys); lay.addLayout(yl)
        bl = QHBoxLayout()
        rb = QPushButton(L('rst')); rb.setMinimumHeight(44); rb.clicked.connect(lambda: (self.zs.setValue(100), self.xs.setValue(0), self.ys.setValue(0)))
        sb = QPushButton(L('save')); sb.setMinimumHeight(44); sb.clicked.connect(self.accept)
        cb = QPushButton(L('close')); cb.setMinimumHeight(44); cb.clicked.connect(self.reject)
        bl.addWidget(rb); bl.addWidget(sb); bl.addWidget(cb); lay.addLayout(bl)
        self.setLayout(lay); self._upd()

    def _upd(self):
        self.sc, self.x, self.y = self.zs.value() / 100.0, self.xs.value(), self.ys.value()
        self.zv.setText(f"{int(self.sc*100)}%")
        if os.path.exists(self.path):
            px = QPixmap(self.path); sw, sh = max(1, int(px.width() * self.sc)), max(1, int(px.height() * self.sc))
            scaled = px.scaled(sw, sh, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            pw, ph = 440, 248
            cx = max(0, min((scaled.width() - pw) // 2 - self.x, scaled.width() - pw))
            cy = max(0, min((scaled.height() - ph) // 2 - self.y, scaled.height() - ph))
            self.prev.setPixmap(scaled.copy(int(cx), int(cy), min(pw, scaled.width()), min(ph, scaled.height())))
        if self.live: self.live(self.path, self.sc, self.x, self.y)

    def vals(self): return self.sc, self.x, self.y

class DelDlg(QDialog):
    def __init__(self, p=None, d=None):
        super().__init__(p); self.d = d or {}
        self.ph = self.d.get('photo', ''); self.psc = self.d.get('photo_scale', 1.0)
        self.px = self.d.get('photo_offset_x', 0); self.py = self.d.get('photo_offset_y', 0)
        self.setWindowTitle(L('edit') if d else L('add')); self.setModal(True); self.setFixedWidth(360); self.setStyleSheet(CSS())
        lay = QVBoxLayout(); lay.setSpacing(12)
        nl = QHBoxLayout(); nl.addWidget(QLabel(L('name'))); self.ni = QLineEdit(self.d.get('name', '')); nl.addWidget(self.ni); lay.addLayout(nl)
        cl = QHBoxLayout(); cl.addWidget(QLabel(L('country'))); self.ci = QLineEdit(self.d.get('country', '')); cl.addWidget(self.ci); lay.addLayout(cl)
        pg = QGroupBox(L('photo')); pl = QVBoxLayout()
        self.pp = QLabel(); self.pp.setFixedSize(90, 90); self.pp.setAlignment(Qt.AlignCenter)
        self.pp.setStyleSheet(f"border: 2px solid {T()['brd']}; border-radius: 45px;"); self._upd_ph()
        pbl = QHBoxLayout()
        sb = QPushButton(L('select')); sb.setMinimumHeight(42); sb.clicked.connect(self._sel)
        self.eb = QPushButton(L('edit')); self.eb.setMinimumHeight(42); self.eb.clicked.connect(self._edit); self.eb.setEnabled(bool(self.ph))
        pbl.addWidget(sb); pbl.addWidget(self.eb); pl.addWidget(self.pp, 0, Qt.AlignCenter); pl.addLayout(pbl); pg.setLayout(pl); lay.addWidget(pg)
        bl = QHBoxLayout()
        svb = QPushButton(L('save')); svb.setMinimumHeight(46); svb.clicked.connect(self.accept)
        cb = QPushButton(L('close')); cb.setMinimumHeight(46); cb.clicked.connect(self.reject)
        bl.addWidget(svb); bl.addWidget(cb); lay.addLayout(bl)
        self.setLayout(lay)

    def _upd_ph(self):
        if self.ph and os.path.exists(self.ph):
            self.pp.setPixmap(circ_px(QPixmap(self.ph), 84, self.psc, self.px, self.py))
            self.pp.setStyleSheet(f"border: 2px solid {T()['acc']}; border-radius: 45px;")
        else: self.pp.setText(L('no_photo')); self.pp.setStyleSheet(f"color: {T()['txt2']}; font-size: 10px; border: 2px solid {T()['brd']}; border-radius: 45px;")

    def _sel(self):
        fp, _ = QFileDialog.getOpenFileName(self, L('select'), '', 'Images (*.png *.jpg *.jpeg *.bmp *.gif)')
        if fp: self.ph, self.psc, self.px, self.py = fp, 1.0, 0, 0; self._upd_ph(); self.eb.setEnabled(True)

    def _edit(self):
        if self.ph and os.path.exists(self.ph):
            d = PhotoEdit(self, self.ph, self.psc, self.px, self.py)
            if d.exec_() == QDialog.Accepted: self.psc, self.px, self.py = d.vals(); self._upd_ph()

    def data(self):
        r = self.d.copy(); r['name'] = self.ni.text().strip(); r['country'] = self.ci.text().strip()
        r['photo'] = self.ph; r['photo_scale'] = self.psc; r['photo_offset_x'] = self.px; r['photo_offset_y'] = self.py
        return r

class PenDlg(QDialog):
    def __init__(self, p, d, save):
        super().__init__(p); self.d, self.save = d, save
        self.setWindowTitle(f"{L('penalties')} - {d['name']}"); self.setModal(True); self.setFixedWidth(380); self.setStyleSheet(CSS())
        lay = QVBoxLayout(); lay.setSpacing(12)
        info = QLabel(f"{d['name']} - {d['country']}"); info.setFont(QFont('Arial', 11, QFont.Bold)); info.setAlignment(Qt.AlignCenter)
        info.setStyleSheet(f"color: {T()['acc']};"); lay.addWidget(info)
        self.sbox = QHBoxLayout(); self._upd(); lay.addLayout(self.sbox)
        ag = QGroupBox(L('add_card')); al = QHBoxLayout()
        ya = QPushButton(L('give_y')); ya.setMinimumHeight(44); ya.setStyleSheet("background: #ffc107; color: #000;"); ya.clicked.connect(self._ya)
        ra = QPushButton(L('give_r')); ra.setMinimumHeight(44); ra.setStyleSheet("background: #f44336; color: #fff;"); ra.clicked.connect(self._ra)
        al.addWidget(ya); al.addWidget(ra); ag.setLayout(al); lay.addWidget(ag)
        rg = QGroupBox(L('rem_card')); rl = QHBoxLayout()
        yr = QPushButton(L('rem_y')); yr.setMinimumHeight(44); yr.setStyleSheet(f"background: {T()['bg3']}; border: 2px solid #ffc107;"); yr.clicked.connect(self._yr)
        rr = QPushButton(L('rem_r')); rr.setMinimumHeight(44); rr.setStyleSheet(f"background: {T()['bg3']}; border: 2px solid #f44336;"); rr.clicked.connect(self._rr)
        rl.addWidget(yr); rl.addWidget(rr); rg.setLayout(rl); lay.addWidget(rg)
        cb = QPushButton(L('close')); cb.setMinimumHeight(46); cb.clicked.connect(self.accept); lay.addWidget(cb, 0, Qt.AlignCenter)
        self.setLayout(lay)

    def _upd(self):
        while self.sbox.count(): w = self.sbox.takeAt(0).widget(); (w.deleteLater() if w else None)
        y, r = self.d.get('yellow_cards', 0), self.d.get('red_cards', 0)
        yl = QLabel(f"{y}"); yl.setFont(QFont('Arial', 18, QFont.Bold)); yl.setAlignment(Qt.AlignCenter)
        yl.setStyleSheet("background: #ffc107; color: #000; padding: 10px 20px; border-radius: 6px;")
        rl = QLabel(f"{r}"); rl.setFont(QFont('Arial', 18, QFont.Bold)); rl.setAlignment(Qt.AlignCenter)
        rl.setStyleSheet("background: #f44336; color: #fff; padding: 10px 20px; border-radius: 6px;")
        self.sbox.addWidget(yl); self.sbox.addWidget(rl)
        if r > 0: bl = QLabel(L('banned')); bl.setFont(QFont('Arial', 10, QFont.Bold)); bl.setStyleSheet(f"color: {T()['err']};"); self.sbox.addWidget(bl)
        self.sbox.addStretch()

    def _ya(self):
        if QMessageBox.question(self, L('yellow'), L('conf_y'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.d['yellow_cards'] = self.d.get('yellow_cards', 0) + 1
            if self.d['yellow_cards'] >= 2: self.d['red_cards'] = self.d.get('red_cards', 0) + 1; self.d['yellow_cards'] = 0; QMessageBox.critical(self, L('banned'), L('two_y'))
            self.save(); self._upd()

    def _ra(self):
        if QMessageBox.question(self, L('red'), L('conf_r'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.d['red_cards'] = self.d.get('red_cards', 0) + 1; self.d['yellow_cards'] = 0; self.save(); self._upd()

    def _yr(self):
        if self.d.get('yellow_cards', 0) <= 0: QMessageBox.warning(self, L('warn'), L('no_card')); return
        if QMessageBox.question(self, L('yellow'), L('conf_ry'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.d['yellow_cards'] = max(0, self.d['yellow_cards'] - 1); self.save(); self._upd()

    def _rr(self):
        if self.d.get('red_cards', 0) <= 0: QMessageBox.warning(self, L('warn'), L('no_card')); return
        if QMessageBox.question(self, L('red'), L('conf_rr'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.d['red_cards'] = max(0, self.d['red_cards'] - 1)
            QMessageBox.information(self, L('ok'), L('can_speak') if self.d['red_cards'] == 0 else L('still_ban'))
            self.save(); self._upd()

class InfoDlg(QDialog):
    def __init__(self, p, d):
        super().__init__(p); self.setWindowTitle(f"{L('info')} - {d['name']}"); self.setModal(True); self.setFixedWidth(340); self.setStyleSheet(CSS())
        lay = QVBoxLayout(); lay.setSpacing(12)
        top = QHBoxLayout()
        ph = QLabel(); ph.setFixedSize(70, 70); ph.setAlignment(Qt.AlignCenter)
        if d.get('photo') and os.path.exists(d['photo']): ph.setPixmap(circ_px(QPixmap(d['photo']), 64, d.get('photo_info_scale', d.get('photo_scale', 1.0)), d.get('photo_info_x', d.get('photo_offset_x', 0)), d.get('photo_info_y', d.get('photo_offset_y', 0))))
        ph.setStyleSheet(f"border: 2px solid {T()['acc']}; border-radius: 35px;"); top.addWidget(ph)
        il = QVBoxLayout()
        nm = QLabel(d['name']); nm.setFont(QFont('Arial', 11, QFont.Bold)); nm.setStyleSheet(f"color: {T()['acc']};")
        ct = QLabel(d['country']); il.addWidget(nm); il.addWidget(ct); top.addLayout(il); top.addStretch(); lay.addLayout(top)
        sg = QGroupBox(L('stats')); sl = QVBoxLayout()
        sc = d.get('speech_count', 0); tt = d.get('total_speech_time', 0); avg = (tt // sc) if sc > 0 else 0
        sl.addWidget(QLabel(f"{L('speeches')}: {sc}")); sl.addWidget(QLabel(f"{L('total')}: {tt//60:02d}:{tt%60:02d}")); sl.addWidget(QLabel(f"{L('avg')}: {avg//60:02d}:{avg%60:02d}"))
        sg.setLayout(sl); lay.addWidget(sg)
        y, r = d.get('yellow_cards', 0), d.get('red_cards', 0)
        cl = QHBoxLayout()
        yl = QLabel(f"{y}"); yl.setFont(QFont('Arial', 14, QFont.Bold)); yl.setStyleSheet("background: #ffc107; color: #000; padding: 6px 14px; border-radius: 4px;")
        rl = QLabel(f"{r}"); rl.setFont(QFont('Arial', 14, QFont.Bold)); rl.setStyleSheet("background: #f44336; color: #fff; padding: 6px 14px; border-radius: 4px;")
        cl.addWidget(yl); cl.addWidget(rl); cl.addStretch(); lay.addLayout(cl)
        cb = QPushButton(L('close')); cb.setMinimumHeight(46); cb.clicked.connect(self.accept); lay.addWidget(cb, 0, Qt.AlignCenter)
        self.setLayout(lay)

class DelW(QWidget):
    clicked = pyqtSignal(dict)
    def __init__(self, d, sc=1.0):
        super().__init__(); self.d, self.sc = d, sc; self.setFixedSize(int(140 * sc), int(175 * sc)); self.setCursor(Qt.PointingHandCursor); self._setup()

    def _setup(self):
        t = T(); s = self.sc; lay = QVBoxLayout(); lay.setAlignment(Qt.AlignCenter); lay.setContentsMargins(4, 4, 4, 4); lay.setSpacing(2)
        y, r = self.d.get('yellow_cards', 0), self.d.get('red_cards', 0)
        if y > 0 or r > 0:
            cl = QHBoxLayout(); cl.setAlignment(Qt.AlignCenter)
            if y > 0: yl = QLabel(f"{y}"); yl.setFont(QFont('Arial', int(8*s), QFont.Bold)); yl.setStyleSheet("background:#ffc107;color:#000;padding:2px 4px;border-radius:3px;"); cl.addWidget(yl)
            if r > 0: rl = QLabel(f"{r}"); rl.setFont(QFont('Arial', int(8*s), QFont.Bold)); rl.setStyleSheet("background:#f44336;color:#fff;padding:2px 4px;border-radius:3px;"); cl.addWidget(rl)
            lay.addLayout(cl)
        ps = int(75 * s); ph = QLabel(); ph.setFixedSize(ps, ps); ph.setAlignment(Qt.AlignCenter)
        bc = "#f44336" if r > 0 else ("#ffc107" if y > 0 else t['acc'])
        if self.d.get('photo') and os.path.exists(self.d['photo']):
            ph.setPixmap(circ_px(QPixmap(self.d['photo']), ps - 6, self.d.get('photo_scale', 1.0), self.d.get('photo_offset_x', 0), self.d.get('photo_offset_y', 0)))
            ph.setStyleSheet(f"border: 3px solid {bc}; border-radius: {ps//2}px;")
        else: ph.setText(L('no_photo')); ph.setStyleSheet(f"color:{t['txt2']};font-size:{int(7*s)}px;border:3px solid {bc};border-radius:{ps//2}px;")
        lay.addWidget(ph, 0, Qt.AlignCenter)
        nm = QLabel(self.d['name']); nm.setAlignment(Qt.AlignCenter); nm.setFont(QFont('Arial', int(9*s), QFont.Bold)); nm.setWordWrap(True); nm.setMaximumWidth(int(130*s)); nm.setStyleSheet(f"color: {t['txt']};"); lay.addWidget(nm)
        ct = QLabel(self.d['country']); ct.setAlignment(Qt.AlignCenter); ct.setFont(QFont('Arial', int(7*s))); ct.setStyleSheet(f"color: {t['txt2']};"); lay.addWidget(ct)
        self.setLayout(lay); self.setStyleSheet(f"DelW {{ background: {t['bg2']}; border: 1px solid {t['brd']}; border-radius: 8px; }} DelW:hover {{ border-color: {t['acc']}; }}")

    def mousePressEvent(self, e): self.clicked.emit(self.d)

class SpeechDlg(QDialog):
    def __init__(self, p, d, sp):
        super().__init__(p); self.setWindowTitle(L('speech')); self.setModal(False); self.setFixedWidth(380)
        self.d, self.sp, self.mw = d, sp, p; self.rem, self.ini, self.on, self.run, self.scr = 60, 60, False, False, False
        self.tmr = QTimer(); self.tmr.timeout.connect(self._tick); t = T(); ban = d.get('red_cards', 0) > 0; self.setStyleSheet(CSS())
        lay = QVBoxLayout(); lay.setSpacing(8)
        if ban: bl = QLabel(L('del_banned')); bl.setAlignment(Qt.AlignCenter); bl.setFont(QFont('Arial', 10, QFont.Bold)); bl.setStyleSheet(f"background: {t['err']}; color: #fff; padding: 8px; border-radius: 6px;"); lay.addWidget(bl)
        il = QHBoxLayout()
        if d.get('photo') and os.path.exists(d['photo']): ph = QLabel(); ph.setPixmap(circ_px(QPixmap(d['photo']), 54, d.get('photo_speech_scale', d.get('photo_scale', 1.0)), d.get('photo_speech_x', d.get('photo_offset_x', 0)), d.get('photo_speech_y', d.get('photo_offset_y', 0)))); ph.setStyleSheet(f"border: 2px solid {t['acc']}; border-radius: 27px;"); il.addWidget(ph)
        it = QVBoxLayout()
        nm = QLabel(d['name']); nm.setFont(QFont('Arial', 11, QFont.Bold)); nm.setStyleSheet(f"color: {t['acc']};")
        ct = QLabel(d['country']); ct.setFont(QFont('Arial', 10)); it.addWidget(nm); it.addWidget(ct); il.addLayout(it); il.addStretch(); lay.addLayout(il)
        ql = QHBoxLayout(); ql.addWidget(QLabel(L('quick')))
        for m in [1, 2, 3, 5]: b = QPushButton(f"{m}"); b.setFixedSize(48, 40); b.clicked.connect(lambda _, s=m*60: self._set(s)); ql.addWidget(b)
        lay.addLayout(ql)
        ml = QHBoxLayout(); ml.addWidget(QLabel(L('manual')))
        self.spin = QSpinBox(); self.spin.setRange(10, 600); self.spin.setValue(60); self.spin.setSuffix(f" {L('sec')}"); self.spin.setMinimumHeight(40); self.spin.valueChanged.connect(self._sp); ml.addWidget(self.spin); lay.addLayout(ml)
        self.disp = QLabel("01:00"); self.disp.setAlignment(Qt.AlignCenter); self.disp.setFont(QFont('Arial', 40, QFont.Bold)); self.disp.setStyleSheet(f"color: {t['ok']};"); lay.addWidget(self.disp)
        ctrl = QHBoxLayout()
        self.start = QPushButton(L('start')); self.start.setMinimumHeight(46); self.start.clicked.connect(self._go)
        self.pause = QPushButton(L('pause')); self.pause.setMinimumHeight(46); self.pause.clicked.connect(self._ps); self.pause.setEnabled(False)
        self.rst = QPushButton(L('reset')); self.rst.setMinimumHeight(46); self.rst.clicked.connect(self._rs)
        if ban: self.start.setEnabled(False)
        ctrl.addWidget(self.start); ctrl.addWidget(self.pause); ctrl.addWidget(self.rst); lay.addLayout(ctrl)
        self.scr_btn = QPushButton(L('show')); self.scr_btn.setMinimumHeight(48); self.scr_btn.clicked.connect(self._tog); lay.addWidget(self.scr_btn)
        pg = QGroupBox(L('penalties')); pl = QHBoxLayout()
        ya = QPushButton("+"); ya.setFixedSize(42, 42); ya.setStyleSheet("background: #ffc107; color: #000; font-size: 20px; font-weight: bold;"); ya.clicked.connect(self._ya)
        yr = QPushButton("−"); yr.setFixedSize(42, 42); yr.setStyleSheet(f"background: {t['bg3']}; border: 2px solid #ffc107; font-size: 20px; font-weight: bold;"); yr.clicked.connect(self._yr)
        ra = QPushButton("+"); ra.setFixedSize(42, 42); ra.setStyleSheet("background: #f44336; color: #fff; font-size: 20px; font-weight: bold;"); ra.clicked.connect(self._ra)
        rr = QPushButton("−"); rr.setFixedSize(42, 42); rr.setStyleSheet(f"background: {t['bg3']}; border: 2px solid #f44336; font-size: 20px; font-weight: bold;"); rr.clicked.connect(self._rr)
        self.plbl = QLabel(); self._pen(); pl.addWidget(ya); pl.addWidget(yr); pl.addWidget(ra); pl.addWidget(rr); pl.addWidget(self.plbl); pl.addStretch(); pg.setLayout(pl); lay.addWidget(pg)
        self.setLayout(lay)

    def _play(self, stype):
        """Ses çal - stype: 'start', 'pause', 'tick', 'end'"""
        if not self.mw.snd_on: return
        try:
            import wave, struct, math
            freqs = {'start': 800, 'pause': 400, 'tick': 1000, 'end': 800}
            durs = {'start': 0.25, 'pause': 0.15, 'tick': 0.06, 'end': 0.25}
            vols = {'start': self.mw.vol_start, 'pause': self.mw.vol_pause, 'tick': self.mw.vol_tick, 'end': self.mw.vol_end}
            f, dur, vol = freqs.get(stype, 800), durs.get(stype, 0.25), vols.get(stype, 80) / 100.0
            if vol <= 0: return
            amp = int(18000 * vol)
            nm = f'snd_{stype}.wav'
            w = wave.open(nm, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
            [w.writeframes(struct.pack('<h', int(amp * math.sin(2 * math.pi * f * i / 44100)))) for i in range(int(dur * 44100))]
            w.close()
            QSound.play(nm)
        except: pass

    def _fmt(self, s): return f"{s//60:02d}:{s%60:02d}"
    def _set(self, s): (self.spin.setValue(s), setattr(self, 'rem', s), self._upd()) if not self.run else None
    def _sp(self): (setattr(self, 'rem', self.spin.value()), self._upd()) if not self.run else None
    def _upd(self): t = T(); self.disp.setText(self._fmt(self.rem)); self.disp.setStyleSheet(f"color: {t['err'] if self.rem <= 10 else t['ok']};"); (self.sp.upd_time(self._fmt(self.rem)) if self.scr and self.sp else None)

    def _tick(self):
        self.rem -= 1; self._upd()
        if self.rem <= 10 and self.rem > 0: self._play('tick')
        if self.rem <= 0: self.tmr.stop(); self.run = False; self.start.setEnabled(True); self.pause.setEnabled(False); self._play('end'); self._save()

    def _go(self): self._play('start'); (setattr(self, 'ini', self.rem), setattr(self, 'on', True)) if not self.on else None; self.run = True; self.tmr.start(1000); self.start.setEnabled(False); self.pause.setEnabled(True); self.spin.setEnabled(False)
    def _ps(self): self._play('pause'); self.run = False; self.tmr.stop(); self.start.setEnabled(True); self.start.setText(L('resume')); self.pause.setEnabled(False)
    def _rs(self): (self._save() if self.on and self.ini > self.rem else None); self.run = False; self.tmr.stop(); self.rem = self.spin.value(); self.ini = self.rem; self.on = False; self._upd(); self.start.setEnabled(True); self.start.setText(L('start')); self.pause.setEnabled(False); self.spin.setEnabled(True)

    def _save(self):
        if not self.on: return
        sp = self.ini - self.rem
        if sp <= 0: return
        self.d['speech_count'] = self.d.get('speech_count', 0) + 1; self.d['total_speech_time'] = self.d.get('total_speech_time', 0) + sp
        if hasattr(self.mw, 'save'): self.mw.save()
        self.on = False

    def _pen(self): y, r = self.d.get('yellow_cards', 0), self.d.get('red_cards', 0); txt = f"  {y}  |  {r}"; txt += f"  {L('banned')}" if r > 0 else ""; self.plbl.setText(txt)

    def _ya(self):
        if QMessageBox.question(self, L('yellow'), L('conf_y'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.d['yellow_cards'] = self.d.get('yellow_cards', 0) + 1
            if self.d['yellow_cards'] >= 2: self.d['red_cards'] = self.d.get('red_cards', 0) + 1; self.d['yellow_cards'] = 0; (self.tmr.stop(), setattr(self, 'run', False), self.start.setEnabled(False), self.pause.setEnabled(False)) if self.run else None; QMessageBox.critical(self, L('banned'), L('two_y'))
            self._ref()

    def _ra(self):
        if QMessageBox.question(self, L('red'), L('conf_r'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
            self.d['red_cards'] = self.d.get('red_cards', 0) + 1; self.d['yellow_cards'] = 0
            if self.run: self.tmr.stop(); self.run = False; self.start.setEnabled(False); self.pause.setEnabled(False)
            self._ref()

    def _yr(self):
        if self.d.get('yellow_cards', 0) <= 0: QMessageBox.warning(self, L('warn'), L('no_card')); return
        if QMessageBox.question(self, L('yellow'), L('conf_ry'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes: self.d['yellow_cards'] = max(0, self.d['yellow_cards'] - 1); self._ref()

    def _rr(self):
        if self.d.get('red_cards', 0) <= 0: QMessageBox.warning(self, L('warn'), L('no_card')); return
        if QMessageBox.question(self, L('red'), L('conf_rr'), QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes: self.d['red_cards'] = max(0, self.d['red_cards'] - 1); (self.start.setEnabled(True) if self.d['red_cards'] == 0 else None); self._ref()

    def _ref(self): self._pen(); (self.mw.save() if hasattr(self.mw, 'save') else None); (self.mw.view() if hasattr(self.mw, 'view') else None); (self.sp.show_del(self.d, self._fmt(self.rem)) if self.scr and self.sp else None)
    def _tog(self): (self.sp.hide_del(), setattr(self, 'scr', False), self.scr_btn.setText(L('show'))) if self.scr else (self.sp.show_del(self.d, self._fmt(self.rem)) if self.sp else None, setattr(self, 'scr', True), self.scr_btn.setText(L('hide')))
    def closeEvent(self, e): (self._save() if self.on and self.ini > self.rem else None); (self.sp.hide_del() if self.scr and self.sp else None); e.accept()

class SetDlg(QDialog):
    def __init__(self, p):
        super().__init__(p); self.mw = p; self.setWindowTitle(L('settings')); self.setModal(True); self.setFixedSize(540, 600); self.setStyleSheet(CSS())
        lay = QVBoxLayout(); lay.setSpacing(15); lay.setContentsMargins(15, 15, 15, 15)
        
        # Sekmeler
        tabs = QTabWidget()
        
        # === EKRAN AYARLARI SEKMESİ ===
        scr_tab = QWidget(); scr_lay = QVBoxLayout(); scr_lay.setSpacing(15); scr_lay.setContentsMargins(15, 20, 15, 15)
        screens = QApplication.screens(); sn = [f"{L('screen')} {i+1}: {s.name()}" for i, s in enumerate(screens)]
        
        mg = QGroupBox(L('mod_scr')); ml = QHBoxLayout()
        self.mc = QComboBox(); self.mc.addItems(sn); self.mc.setCurrentIndex(min(p.ms, len(screens)-1))
        ml.addWidget(self.mc); mg.setLayout(ml); scr_lay.addWidget(mg)
        
        pg = QGroupBox(L('proj_scr')); pl = QVBoxLayout()
        self.pc = QComboBox(); self.pc.addItems(sn); self.pc.setCurrentIndex(min(p.ps, len(screens)-1)); pl.addWidget(self.pc)
        self.fs = QCheckBox(L('full')); self.fs.setChecked(p.full); pl.addWidget(self.fs)
        pg.setLayout(pl); scr_lay.addWidget(pg)
        
        bg = QGroupBox(L('saver')); bl = QVBoxLayout()
        self.bp, self.bsc, self.bx, self.by = p.bg, p.bsc, p.bx, p.by
        bbl = QHBoxLayout()
        sel = QPushButton(L('sel_bg')); sel.setMinimumHeight(40); sel.clicked.connect(self._sel)
        self.eb = QPushButton(L('edit_bg')); self.eb.setMinimumHeight(40); self.eb.clicked.connect(self._edit); self.eb.setEnabled(bool(self.bp))
        clr = QPushButton(L('clear')); clr.setMinimumHeight(40); clr.clicked.connect(self._clr)
        bbl.addWidget(sel); bbl.addWidget(self.eb); bbl.addWidget(clr); bl.addLayout(bbl)
        self.blbl = QLabel(os.path.basename(self.bp) if self.bp else L('none')); self.blbl.setStyleSheet(f"color: {T()['txt2']};"); bl.addWidget(self.blbl)
        prev = QPushButton(L('preview')); prev.setMinimumHeight(40); prev.clicked.connect(self._prev); bl.addWidget(prev)
        bg.setLayout(bl); scr_lay.addWidget(bg)
        scr_lay.addStretch()
        scr_tab.setLayout(scr_lay)
        tabs.addTab(scr_tab, L('screen_settings'))
        
        # === SES AYARLARI SEKMESİ ===
        snd_tab = QWidget(); snd_lay = QVBoxLayout(); snd_lay.setSpacing(18); snd_lay.setContentsMargins(15, 20, 15, 15)
        
        # Sesler açık/kapalı
        self.snd_on = QCheckBox(L('sound_enabled')); self.snd_on.setChecked(p.snd_on); self.snd_on.setMinimumHeight(35)
        snd_lay.addWidget(self.snd_on)
        
        # Başlatma sesi
        sg1 = QGroupBox(L('vol_start')); sl1 = QHBoxLayout()
        self.vol_start = QSlider(Qt.Horizontal); self.vol_start.setRange(0, 100); self.vol_start.setValue(p.vol_start)
        self.vs_lbl = QLabel(f"{p.vol_start}%"); self.vs_lbl.setMinimumWidth(45)
        self.vol_start.valueChanged.connect(lambda v: self.vs_lbl.setText(f"{v}%"))
        ts1 = QPushButton(L('test_sound')); ts1.setMinimumHeight(36); ts1.clicked.connect(lambda: self._test('start'))
        sl1.addWidget(self.vol_start); sl1.addWidget(self.vs_lbl); sl1.addWidget(ts1)
        sg1.setLayout(sl1); snd_lay.addWidget(sg1)
        
        # Durdurma sesi
        sg2 = QGroupBox(L('vol_pause')); sl2 = QHBoxLayout()
        self.vol_pause = QSlider(Qt.Horizontal); self.vol_pause.setRange(0, 100); self.vol_pause.setValue(p.vol_pause)
        self.vp_lbl = QLabel(f"{p.vol_pause}%"); self.vp_lbl.setMinimumWidth(45)
        self.vol_pause.valueChanged.connect(lambda v: self.vp_lbl.setText(f"{v}%"))
        ts2 = QPushButton(L('test_sound')); ts2.setMinimumHeight(36); ts2.clicked.connect(lambda: self._test('pause'))
        sl2.addWidget(self.vol_pause); sl2.addWidget(self.vp_lbl); sl2.addWidget(ts2)
        sg2.setLayout(sl2); snd_lay.addWidget(sg2)
        
        # Tik-tak sesi
        sg3 = QGroupBox(L('vol_tick')); sl3 = QHBoxLayout()
        self.vol_tick = QSlider(Qt.Horizontal); self.vol_tick.setRange(0, 100); self.vol_tick.setValue(p.vol_tick)
        self.vt_lbl = QLabel(f"{p.vol_tick}%"); self.vt_lbl.setMinimumWidth(45)
        self.vol_tick.valueChanged.connect(lambda v: self.vt_lbl.setText(f"{v}%"))
        ts3 = QPushButton(L('test_sound')); ts3.setMinimumHeight(36); ts3.clicked.connect(lambda: self._test('tick'))
        sl3.addWidget(self.vol_tick); sl3.addWidget(self.vt_lbl); sl3.addWidget(ts3)
        sg3.setLayout(sl3); snd_lay.addWidget(sg3)
        
        # Bitiş sesi
        sg4 = QGroupBox(L('vol_end')); sl4 = QHBoxLayout()
        self.vol_end = QSlider(Qt.Horizontal); self.vol_end.setRange(0, 100); self.vol_end.setValue(p.vol_end)
        self.ve_lbl = QLabel(f"{p.vol_end}%"); self.ve_lbl.setMinimumWidth(45)
        self.vol_end.valueChanged.connect(lambda v: self.ve_lbl.setText(f"{v}%"))
        ts4 = QPushButton(L('test_sound')); ts4.setMinimumHeight(36); ts4.clicked.connect(lambda: self._test('end'))
        sl4.addWidget(self.vol_end); sl4.addWidget(self.ve_lbl); sl4.addWidget(ts4)
        sg4.setLayout(sl4); snd_lay.addWidget(sg4)
        
        snd_lay.addStretch()
        snd_tab.setLayout(snd_lay)
        tabs.addTab(snd_tab, L('sound_settings'))
        
        lay.addWidget(tabs)
        
        # Butonlar
        btns = QHBoxLayout()
        sb = QPushButton(L('save')); sb.setMinimumHeight(48); sb.clicked.connect(self._sv)
        cb = QPushButton(L('close')); cb.setMinimumHeight(48); cb.clicked.connect(self.reject)
        btns.addWidget(sb); btns.addWidget(cb); lay.addLayout(btns)
        self.setLayout(lay)
    
    def _test(self, stype):
        try:
            import wave, struct, math
            freqs = {'start': 800, 'pause': 400, 'tick': 1000, 'end': 800}
            durs = {'start': 0.25, 'pause': 0.15, 'tick': 0.06, 'end': 0.25}
            vols = {'start': self.vol_start.value(), 'pause': self.vol_pause.value(), 
                    'tick': self.vol_tick.value(), 'end': self.vol_end.value()}
            f, dur, vol = freqs[stype], durs[stype], vols[stype] / 100.0
            amp = int(18000 * vol)
            nm = f'test_{stype}.wav'
            w = wave.open(nm, 'w'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
            [w.writeframes(struct.pack('<h', int(amp * math.sin(2 * math.pi * f * i / 44100)))) for i in range(int(dur * 44100))]
            w.close()
            QSound.play(nm)
        except: pass

    def _sel(self):
        fp, _ = QFileDialog.getOpenFileName(self, L('sel_bg'), '', 'Images (*.png *.jpg *.jpeg *.gif *.bmp)')
        if fp: self.bp, self.bsc, self.bx, self.by = fp, 1.0, 0, 0; self.blbl.setText(os.path.basename(fp)); self.eb.setEnabled(True); (self.mw.sp.set_bg(fp, 1.0, 0, 0) if self.mw.sp else None)

    def _edit(self):
        if self.bp and os.path.exists(self.bp):
            def live(p, s, x, y): (self.mw.sp.set_bg(p, s, x, y) if self.mw.sp else None)
            d = BgEdit(self, self.bp, self.bsc, self.bx, self.by, live)
            if d.exec_() == QDialog.Accepted: self.bsc, self.bx, self.by = d.vals()

    def _clr(self): self.bp, self.bsc, self.bx, self.by = '', 1.0, 0, 0; self.blbl.setText(L('none')); self.eb.setEnabled(False); (self.mw.sp.set_bg('', 1.0, 0, 0) if self.mw.sp else None)

    def _prev(self):
        if self.mw.sp and not self.mw.sp.isVisible():
            si = self.pc.currentIndex(); screens = QApplication.screens()
            if si < len(screens): self.mw.sp.setGeometry(screens[si].geometry())
            if self.fs.isChecked(): self.mw.sp.showFullScreen()
            else: self.mw.sp.show()

    def _sv(self):
        self.mw.ms, self.mw.ps, self.mw.full = self.mc.currentIndex(), self.pc.currentIndex(), self.fs.isChecked()
        self.mw.bg, self.mw.bsc, self.mw.bx, self.mw.by = self.bp, self.bsc, self.bx, self.by
        # Ses ayarları
        self.mw.snd_on = self.snd_on.isChecked()
        self.mw.vol_start = self.vol_start.value()
        self.mw.vol_pause = self.vol_pause.value()
        self.mw.vol_tick = self.vol_tick.value()
        self.mw.vol_end = self.vol_end.value()
        self.mw.save_set()
        if self.mw.sp:
            self.mw.sp.set_bg(self.bp, self.bsc, self.bx, self.by); screens = QApplication.screens()
            if self.mw.ps < len(screens): self.mw.sp.setGeometry(screens[self.mw.ps].geometry())
            if self.mw.full: self.mw.sp.showFullScreen()
        QMessageBox.information(self, L('ok'), L('saved')); self.accept()

class Main(QMainWindow):
    def __init__(self):
        super().__init__(); self.dels = []; self.ms = 0; self.ps = 1 if len(QApplication.screens()) > 1 else 0
        self.full = True; self.bg, self.bsc, self.bx, self.by = '', 1.0, 0, 0; self.sp = None; self.sc = 1.0
        # Ses ayarları varsayılanlar
        self.snd_on = True; self.vol_start = 80; self.vol_pause = 60; self.vol_tick = 50; self.vol_end = 100
        self._load_app(); self._load_dels(); self._load_set()
        self.setWindowTitle(L('title')); self.setMinimumSize(600, 400); self.setWindowFlags(Qt.FramelessWindowHint)
        # İkon ayarla - EXE ve normal mod için
        self._set_icon()
        self._ui(); self._theme(); self.view(); QTimer.singleShot(300, self._sp_init)
    
    def _get_icon_path(self):
        if getattr(sys, 'frozen', False): base = sys._MEIPASS
        else: base = os.path.dirname(os.path.abspath(__file__))
        ico = os.path.join(base, 'mun.ico')
        if os.path.exists(ico): return ico
        ico2 = os.path.join(os.path.dirname(sys.executable if getattr(sys, 'frozen', False) else __file__), 'mun.ico')
        if os.path.exists(ico2): return ico2
        return None
    
    def _set_icon(self):
        ico = self._get_icon_path()
        if ico: self.setWindowIcon(QIcon(ico))

    def _sp_init(self):
        self.sp = SpeakerWin(); self.sp.set_bg(self.bg, self.bsc, self.bx, self.by)
        screens = QApplication.screens()
        if self.ps < len(screens): self.sp.setGeometry(screens[self.ps].geometry())
        if self.full: self.sp.showFullScreen()
        else: self.sp.show()

    def _ui(self):
        cw = QWidget(); self.setCentralWidget(cw); self.ml = QVBoxLayout(); self.ml.setSpacing(10); self.ml.setContentsMargins(12, 10, 12, 12)
        self.tb = QHBoxLayout()
        self.tt = QLabel(L('title')); self.tt.setFont(QFont('Arial', 15, QFont.Bold)); self.tb.addWidget(self.tt); self.tb.addStretch()
        self.devb = QPushButton("👨‍💻"); self.devb.setFixedSize(40, 36); self.devb.clicked.connect(lambda: DevDlg(self).exec_()); self.devb.setToolTip(L('developer'))
        self.lb = QPushButton(_lang.upper()); self.lb.setFixedSize(44, 36); self.lb.clicked.connect(self._lang)
        self.thb = QPushButton("☀" if _th == 'dark' else "☾"); self.thb.setFixedSize(40, 36); self.thb.clicked.connect(self._th)
        self.hb = QPushButton("?"); self.hb.setFixedSize(40, 36); self.hb.clicked.connect(lambda: HelpDlg(self).exec_())
        self.minb = QPushButton("−"); self.minb.setFixedSize(40, 36); self.minb.clicked.connect(self.showMinimized)
        self.maxb = QPushButton("□"); self.maxb.setFixedSize(40, 36); self.maxb.clicked.connect(self._max)
        self.clb = QPushButton("×"); self.clb.setFixedSize(40, 36); self.clb.clicked.connect(self.close)
        for b in [self.devb, self.lb, self.thb, self.hb, self.minb, self.maxb, self.clb]: self.tb.addWidget(b)
        self.ml.addLayout(self.tb)
        self.bl = QHBoxLayout()
        self.ab = QPushButton(L('add')); self.ab.setMinimumHeight(48); self.ab.clicked.connect(self._add)
        self.vb = QPushButton(L('delegates')); self.vb.setMinimumHeight(48); self.vb.clicked.connect(self.view)
        self.sb = QPushButton(L('settings')); self.sb.setMinimumHeight(48); self.sb.clicked.connect(lambda: SetDlg(self).exec_())
        self.bl.addWidget(self.ab); self.bl.addWidget(self.vb); self.bl.addWidget(self.sb); self.ml.addLayout(self.bl)
        self.cont = QWidget(); self.grid = QGridLayout(); self.grid.setSpacing(10); self.cont.setLayout(self.grid)
        self.scroll = QScrollArea(); self.scroll.setWidget(self.cont); self.scroll.setWidgetResizable(True)
        self.scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded); self.scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        self.ml.addWidget(self.scroll)
        self.grip = QSizeGrip(self); self.grip.setFixedSize(20, 20)
        cw.setLayout(self.ml); self.drag = None

    def resizeEvent(self, e):
        super().resizeEvent(e); self.grip.move(self.width() - 20, self.height() - 20)
        self.sc = max(0.8, min(1.5, self.width() / 700)); self._scale()

    def _scale(self):
        s = self.sc; self.tt.setFont(QFont('Arial', int(15 * s), QFont.Bold))
        bh = int(36 * s)
        for b in [self.devb, self.lb, self.thb, self.hb, self.minb, self.maxb, self.clb]: b.setFixedHeight(bh); b.setFont(QFont('Arial', int(12 * s)))
        self.lb.setFixedWidth(int(44 * s))
        for b in [self.devb, self.thb, self.hb, self.minb, self.maxb, self.clb]: b.setFixedWidth(int(40 * s))
        mbh = int(48 * s)
        for b in [self.ab, self.vb, self.sb]: b.setMinimumHeight(mbh); b.setFont(QFont('Arial', int(12 * s)))
        self.view()

    def mousePressEvent(self, e): (setattr(self, 'drag', e.globalPos() - self.frameGeometry().topLeft()) if e.button() == Qt.LeftButton and e.pos().y() < 55 else None)
    def mouseMoveEvent(self, e): (self.move(e.globalPos() - self.drag) if self.drag and e.buttons() == Qt.LeftButton else None)
    def mouseReleaseEvent(self, e): self.drag = None
    def _max(self): self.showNormal() if self.isMaximized() else self.showMaximized()

    def _add(self):
        d = DelDlg(self)
        if d.exec_() == QDialog.Accepted:
            data = d.data()
            if data['name'] and data['country']: self.dels.append(data); self.save(); self.view(); QMessageBox.information(self, L('ok'), L('added'))

    def view(self):
        for i in reversed(range(self.grid.count())): w = self.grid.itemAt(i).widget(); (w.setParent(None) if w else None)
        if not self.dels: lbl = QLabel(L('no_del')); lbl.setAlignment(Qt.AlignCenter); lbl.setFont(QFont('Arial', int(12 * self.sc))); lbl.setStyleSheet(f"color: {T()['txt2']};"); self.grid.addWidget(lbl, 0, 0); return
        # Max 5 sütun, delegeye göre hesapla
        cols = min(5, max(3, len(self.dels)))  # 3-5 arası sütun
        if len(self.dels) > 15:  # 15'ten fazla ise yatay kaydırma için genişlik ayarla
            cols = 5
            self.cont.setMinimumWidth(cols * int(150 * self.sc))
        else:
            self.cont.setMinimumWidth(0)
        c, r = 0, 0
        for d in self.dels: w = DelW(d, self.sc); w.clicked.connect(self._menu); self.grid.addWidget(w, r, c); c += 1; (c, r) = (0, r + 1) if c >= cols else (c, r)

    def _menu(self, d):
        m = QMessageBox(self); m.setWindowTitle(L('ops')); m.setText(f"{d['name']} - {d['country']}"); m.setStyleSheet(CSS())
        r = d.get('red_cards', 0)
        if r > 0: m.setIcon(QMessageBox.Critical); m.setInformativeText(L('del_banned'))
        speak = m.addButton(L('speak'), QMessageBox.ActionRole)
        pen = m.addButton(L('penalties'), QMessageBox.ActionRole)
        photo = m.addButton(L('edit_photo'), QMessageBox.ActionRole)
        info = m.addButton(L('info'), QMessageBox.ActionRole)
        edit = m.addButton(L('edit'), QMessageBox.ActionRole)
        delete = m.addButton(L('delete'), QMessageBox.ActionRole)
        m.addButton(L('close'), QMessageBox.RejectRole)
        if r > 0: speak.setEnabled(False)
        if not d.get('photo'): photo.setEnabled(False)
        m.exec_(); clicked = m.clickedButton()
        if clicked == speak: SpeechDlg(self, d, self.sp).show()
        elif clicked == pen: PenDlg(self, d, lambda: (self.save(), self.view())).exec_()
        elif clicked == photo: self._ph(d)
        elif clicked == info: InfoDlg(self, d).exec_()
        elif clicked == edit: self._ed(d)
        elif clicked == delete: self._del(d)

    def _ph(self, d):
        if d.get('photo') and os.path.exists(d['photo']):
            dlg = MultiPhotoEdit(self, d)
            if dlg.exec_() == QDialog.Accepted:
                dlg.apply()
                self.save()
                self.view()

    def _ed(self, d):
        dlg = DelDlg(self, d)
        if dlg.exec_() == QDialog.Accepted: new = dlg.data(); idx = self.dels.index(d); self.dels[idx] = new; self.save(); self.view()

    def _del(self, d):
        if QMessageBox.question(self, L('warn'), f"{d['name']} {L('confirm_del')}", QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes: self.dels.remove(d); self.save(); self.view()

    def save(self):
        with open('delegates.json', 'w', encoding='utf-8') as f: json.dump(self.dels, f, ensure_ascii=False, indent=2)

    def _load_dels(self):
        try:
            if os.path.exists('delegates.json'):
                with open('delegates.json', 'r', encoding='utf-8') as f: self.dels = json.load(f)
        except: self.dels = []

    def save_set(self):
        with open('screen_settings.json', 'w') as f: json.dump({
            'ms': self.ms, 'ps': self.ps, 'full': self.full, 'bg': self.bg, 'bsc': self.bsc, 'bx': self.bx, 'by': self.by,
            'snd_on': self.snd_on, 'vol_start': self.vol_start, 'vol_pause': self.vol_pause, 'vol_tick': self.vol_tick, 'vol_end': self.vol_end
        }, f)

    def _load_set(self):
        try:
            if os.path.exists('screen_settings.json'):
                with open('screen_settings.json', 'r') as f:
                    s = json.load(f)
                    self.ms, self.ps, self.full = s.get('ms', 0), s.get('ps', 1), s.get('full', True)
                    self.bg, self.bsc, self.bx, self.by = s.get('bg', ''), s.get('bsc', 1.0), s.get('bx', 0), s.get('by', 0)
                    self.snd_on = s.get('snd_on', True)
                    self.vol_start = s.get('vol_start', 80)
                    self.vol_pause = s.get('vol_pause', 60)
                    self.vol_tick = s.get('vol_tick', 50)
                    self.vol_end = s.get('vol_end', 100)
        except: pass

    def _save_app(self):
        with open('app_settings.json', 'w') as f: json.dump({'lang': _lang, 'theme': _th}, f)

    def _load_app(self):
        global _lang, _th
        try:
            if os.path.exists('app_settings.json'):
                with open('app_settings.json', 'r') as f: s = json.load(f); _lang, _th = s.get('lang', 'tr'), s.get('theme', 'dark')
        except: pass

    def _lang(self):
        global _lang; _lang = 'en' if _lang == 'tr' else 'tr'; self.lb.setText(_lang.upper()); self._txt(); self._save_app()

    def _txt(self): self.tt.setText(L('title')); self.setWindowTitle(L('title')); self.ab.setText(L('add')); self.vb.setText(L('delegates')); self.sb.setText(L('settings')); self.view()

    def _th(self):
        global _th; _th = 'light' if _th == 'dark' else 'dark'; self._theme(); self._save_app()

    def _theme(self):
        t = T(); self.thb.setText("☀" if _th == 'dark' else "☾")
        self.setStyleSheet(f"QMainWindow {{ background: {t['bg']}; }} QWidget {{ background: {t['bg']}; color: {t['txt']}; }} QScrollArea {{ background: {t['bg2']}; border: none; }} QPushButton {{ background: {t['acc']}; color: {t['btn']}; border: none; border-radius: 6px; font-weight: 500; }} QPushButton:hover {{ background: {t['acc2']}; }}")
        self.tt.setStyleSheet(f"color: {t['acc']};"); self.clb.setStyleSheet(f"background: {t['err']}; color: #fff;"); self.view()

    def closeEvent(self, e): (self.sp.close() if self.sp else None); e.accept()

if __name__ == '__main__':
    # Windows görev çubuğunda ikon görünsün
    try:
        from ctypes import windll
        windll.shell32.SetCurrentProcessExplicitAppUserModelID('mun.delegate.app.1.0')
    except: pass
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    # Uygulama ikonu - EXE ve normal mod için
    def get_icon_path():
        # PyInstaller EXE modunda
        if getattr(sys, 'frozen', False):
            base = sys._MEIPASS
        else:
            base = os.path.dirname(os.path.abspath(__file__))
        ico = os.path.join(base, 'mun.ico')
        if os.path.exists(ico): return ico
        # EXE yanında ara
        ico2 = os.path.join(os.path.dirname(sys.executable), 'mun.ico')
        if os.path.exists(ico2): return ico2
        return None
    icon_path = get_icon_path()
    if icon_path: app.setWindowIcon(QIcon(icon_path))
    w = Main()
    w.show()
    sys.exit(app.exec_())
