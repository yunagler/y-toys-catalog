(function() {
    var WA = '972544567610';
    var cart = {};

    // ========== EVENT DELEGATION ==========
    document.addEventListener('click', function(e) {
        var t = e.target;
        if (t.classList.contains('qty-plus')) { e.stopPropagation(); qtyChange(t.dataset.sku, 1); return; }
        if (t.classList.contains('qty-minus')) { e.stopPropagation(); qtyChange(t.dataset.sku, -1); return; }
        if (t.closest('#orderFab')) { openPanel(); return; }
        if (t.closest('#orderClose') || t.id === 'orderOverlay') { closePanel(); return; }
        if (t.closest('#waSendBtn')) { sendWA(); return; }
        if (t.closest('#orderClear')) { cart = {}; refreshAll(); closePanel(); return; }
        if (t.closest('#lightboxClose') || t.id === 'lightbox') { closeLB(); return; }
        var card = t.closest('.product-card');
        if (card && !t.closest('.card-order-row')) { openLB(card); }
    });

    // ========== QTY - multiples of minimum ==========
    function qtyChange(sku, dir) {
        var card = document.querySelector('[data-sku="' + sku + '"]');
        if (!card) return;
        var min = parseInt(card.dataset.min) || 1;
        var cur = cart[sku] || 0;
        if (dir > 0) {
            cur = cur === 0 ? min : cur + min;
        } else {
            cur = cur - min;
            if (cur < 0) cur = 0;
        }
        if (cur > 0) { cart[sku] = cur; } else { delete cart[sku]; }
        refreshAll();
    }

    // ========== REFRESH ALL ==========
    function refreshAll() {
        var keys = Object.keys(cart);
        document.querySelectorAll('.product-card').forEach(function(card) {
            var sku = card.dataset.sku;
            var display = document.getElementById('qty-' + sku);
            var row = card.querySelector('.card-order-row');
            var qty = cart[sku] || 0;
            if (display) {
                display.textContent = qty || '0';
                display.className = 'qty-display' + (qty > 0 ? ' has-qty' : '');
            }
            if (row) { row.className = 'card-order-row' + (qty > 0 ? ' active' : ''); }
        });
        var fab = document.getElementById('orderFab');
        var badge = document.getElementById('fabBadge');
        if (keys.length > 0) {
            fab.classList.add('visible');
            badge.textContent = keys.length;
        } else {
            fab.classList.remove('visible');
        }
    }

    // ========== ORDER PANEL ==========
    function openPanel() {
        var keys = Object.keys(cart);
        if (keys.length === 0) return;
        var list = document.getElementById('orderList');
        var html = '';
        var totalQty = 0;
        keys.forEach(function(sku) {
            var card = document.querySelector('[data-sku="' + sku + '"]');
            var name = card ? card.dataset.name : sku;
            var qty = cart[sku];
            totalQty += qty;
            html += '<div class="order-row">' +
                '<span class="order-row-name">' + name + '</span>' +
                '<span class="order-row-sku">' + sku + '</span>' +
                '<span class="order-row-qty">' + qty + ' יח</span>' +
            '</div>';
        });
        list.innerHTML = html;
        document.getElementById('orderTotal').textContent = keys.length + ' פריטים | ' + totalQty + ' יחידות';
        document.getElementById('orderOverlay').classList.add('open');
        document.getElementById('orderPanel').classList.add('open');
    }
    function closePanel() {
        document.getElementById('orderOverlay').classList.remove('open');
        document.getElementById('orderPanel').classList.remove('open');
    }

    // ========== SEND WHATSAPP ==========
    function sendWA() {
        var name = document.getElementById('custName').value.trim();
        var phone = document.getElementById('custPhone').value.trim();
        var keys = Object.keys(cart);
        if (keys.length === 0) { alert('הסל ריק'); return; }

        var lines = [];
        lines.push('*הזמנה מ-Y שיווק צעצועים*');
        lines.push('');
        if (name) lines.push('שם: ' + name);
        if (phone) lines.push('טלפון: ' + phone);
        lines.push('');

        var totalQty = 0;
        var n = 1;
        keys.forEach(function(sku) {
            var card = document.querySelector('[data-sku="' + sku + '"]');
            var prodName = card ? card.dataset.name : sku;
            var qty = cart[sku];
            totalQty += qty;
            lines.push(n + '. ' + prodName);
            lines.push('   ' + sku + ' | כמות: ' + qty);
            n++;
        });

        lines.push('');
        lines.push('סה"כ: ' + keys.length + ' פריטים, ' + totalQty + ' יחידות');
        lines.push('');
        lines.push('אשמח להצעת מחיר!');

        var msg = lines.join('\n');
        var url = 'https://wa.me/' + WA + '?text=' + encodeURIComponent(msg);
        window.location.href = url;
    }

    // ========== LIGHTBOX ==========
    function openLB(card) {
        var img = card.querySelector('.product-image-wrap img');
        var nm = card.querySelector('.product-name').textContent;
        var sk = card.querySelector('.product-sku').textContent;
        var mb = card.querySelector('.min-badge');
        if (img) document.getElementById('lightboxImg').src = img.src;
        document.getElementById('lightboxName').textContent = nm;
        document.getElementById('lightboxSku').textContent = sk;
        document.getElementById('lightboxMin').textContent = mb ? mb.textContent : '';
        document.getElementById('lightbox').classList.add('active');
    }
    function closeLB() { document.getElementById('lightbox').classList.remove('active'); }

    // ========== SEARCH ==========
    document.getElementById('searchInput').addEventListener('input', function() {
        var q = this.value.trim().toLowerCase();
        var visible = 0;
        document.querySelectorAll('.product-card').forEach(function(card) {
            var ok = !q || card.dataset.name.toLowerCase().indexOf(q) >= 0 || card.dataset.sku.toLowerCase().indexOf(q) >= 0;
            card.style.display = ok ? '' : 'none';
            if (ok) visible++;
        });
        document.querySelectorAll('.category-section').forEach(function(sec) {
            sec.style.display = sec.querySelectorAll('.product-card:not([style*="display: none"])').length === 0 ? 'none' : '';
        });
        document.getElementById('resultsCount').textContent = visible + ' מוצרים';
        document.getElementById('noResults').classList.toggle('visible', visible === 0);
    });

    // ========== VIEW TOGGLE ==========
    document.querySelectorAll('.view-btn').forEach(function(btn) {
        btn.addEventListener('click', function() {
            document.querySelectorAll('.view-btn').forEach(function(b) { b.classList.remove('active'); });
            this.classList.add('active');
            var v = this.dataset.view;
            document.querySelectorAll('.products-grid').forEach(function(g) { g.classList.toggle('list-view', v === 'list'); });
        });
    });

    // ========== SCROLL ==========
    window.addEventListener('scroll', function() {
        document.getElementById('toolbar').classList.toggle('scrolled', window.scrollY > 100);
        document.getElementById('backToTop').classList.toggle('visible', window.scrollY > 600);
    });
    document.getElementById('backToTop').addEventListener('click', function() {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    // ========== CATEGORY CHIPS ==========
    document.querySelectorAll('.cat-chip').forEach(function(chip) {
        chip.addEventListener('click', function(e) {
            e.preventDefault();
            var target = document.getElementById(this.dataset.category);
            if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
    });

    refreshAll();
})();
