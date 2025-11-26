document.addEventListener('DOMContentLoaded', () => {
    const toggleButton = document.getElementById('dark-mode-toggle');
    const body = document.body;

    // 1. Kullanıcının Daha Önceki Tercihini Kontrol Et (localStorage)
    const savedTheme = localStorage.getItem('theme');
    
    if (savedTheme === 'dark') {
        body.classList.add('dark-mode');
        toggleButton.textContent = '☀️ Açık Mod';
    } else {
        body.classList.remove('dark-mode');
        toggleButton.textContent = '🌙 Karanlık Mod';
    }

    // 2. Butona Tıklama İşlemi
    toggleButton.addEventListener('click', () => {
        // body etiketinde 'dark-mode' sınıfını ekle/kaldır
        body.classList.toggle('dark-mode');
        
        // Tercihi kaydet ve buton metnini değiştir
        if (body.classList.contains('dark-mode')) {
            localStorage.setItem('theme', 'dark');
            toggleButton.textContent = '☀️ Açık Mod';
        } else {
            localStorage.setItem('theme', 'light');
            toggleButton.textContent = '🌙 Karanlık Mod';
        }
    });
});