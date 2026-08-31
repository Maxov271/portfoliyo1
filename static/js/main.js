$(function() {

    $(window).on('load', function() {
        $('.page-loader').delay('500').fadeOut(1000);
    });

    $(document).ready(function() {

        $(document).on('click', '.icon-menu', function() {
            $('.responsive-sidebar-menu').addClass('active');
        });
        $(document).on('click', '.responsive-sidebar-menu .overlay', function() {
            $('.responsive-sidebar-menu').removeClass('active');
        });

        $(document).on('click', '.menu li .scroll-to', function() {
            $('.responsive-sidebar-menu').removeClass('active');
        })


        $(document).on('click', ".color-boxed a", function() {
            $(".color-boxed a").removeClass("clr-active");
            $(this).addClass("clr-active");
        });

        $(document).on('click', ".global-color .setting-toggle", function() {
            $(".global-color").addClass("active");
        });

        $(document).on('click', ".global-color .inner .overlay, .global-color .inner .global-color-option .close-settings", function() {
            $(".global-color").removeClass("active");
        });

    });

    $(window).scroll(function() {

        var windscroll = $(window).scrollTop();
        if (windscroll >= 0) {
            $('.page-section').each(function(i) {
                if ($(this).position().top <= windscroll - -1) {
                    $('.scroll-nav .scroll-to.active').removeClass('active');
                    $('.scroll-nav .scroll-to').eq(i).addClass('active');
                    $('.scroll-nav-responsive a.active').removeClass('active');
                    $('.scroll-nav-responsive a').eq(i).addClass('active');
                }
            });

        } else {

            $('.scroll-nav .scroll-to.active').removeClass('active');
            $('.scroll-nav .scroll-to:first').addClass('active');
            $('.scroll-nav-responsive a.active').removeClass('active');
            $('.scroll-nav-responsive a:first').addClass('active');
        }

        if (windscroll >= 0) {
            $('.scroll-to-page').each(function(i) {

                var wscrolldecress = windscroll + 1;
                // console.log(wscrolldecress);
                if ($(this).position().top <= wscrolldecress - 0) {
                    $('.scroll-nav .scroll-to.active').removeClass('active');
                    $('.scroll-nav .scroll-to').eq(i).addClass('active');
                    $('.scroll-nav-responsive a.active').removeClass('active');
                    $('.scroll-nav-responsive a').eq(i).addClass('active');
                }
            });

        } else {
            $('.scroll-nav .scroll-to.active').removeClass('active');
            $('.scroll-nav .scroll-to:first').addClass('active');
            $('.scroll-nav-responsive a.active').removeClass('active');
            $('.scroll-nav-responsive a:first').addClass('active');
        }

    }).scroll();







    if ($('.testimonial-slider').length) {
        var testimonial = $('.testimonial-slider').owlCarousel({
            items: 1,
            margin: 30,
            stagePadding: 0,
            smartSpeed: 450,
            autoHeight: true,
            loop: false,
            nav: false,
            dots: false,
            onInitialized: counter, //When the plugin has initialized.
            onTranslated: counter //When the translation of the stage has finished.
        });

        $('.testimonial-nav .next').on('click', function() {
            testimonial.trigger('next.owl.carousel');
        })
        $('.testimonial-nav .prev').on('click', function() {
            testimonial.trigger('prev.owl.carousel', [300]);
        })


        function counter(event) {
            var element = event.target; // DOM element, in this example .owl-carousel
            var items = event.item.count; // Number of items
            var item = event.item.index + 1; // Position of the current item

            // it loop is true then reset counter from 1
            if (item > items) {
                item = item - items
            }
            $('#testimonial-slide-count').html("<span class='left'>" + item + "</span> / " + items)
        }
    }

    // function remove_is_active() {
    //     $(".menu .scroll-to").removeClass("active");
    // }

    // gsap.registerPlugin(ScrollTrigger, ScrollToPlugin);

    // var container = document.querySelector("#smooth-content");

    // var height;
    // function setHeight() {
    //     height = container.clientHeight;


    //     document.body.style.height = height + "px";
    // }
    // ScrollTrigger.addEventListener("refreshInit", setHeight);

    // gsap.to(container, {
    //     y: () => -(height - document.documentElement.clientHeight),
    //     ease: "none",
    //     scrollTrigger: {
    //         trigger: container,
    //         start: "top top",
    //         end: "bottom bottom",
    //         scrub: 1,
    //         invalidateOnRefresh: true,
    //     }
    // });



    // Array.prototype.slice.call(document.querySelectorAll(".page-section")).forEach(function (e, t) {
    //     ScrollTrigger.create({
    //         trigger: e,
    //         id: t + 1,
    //         start: "top center",
    //         end: function () {
    //             return "+=".concat(e.clientHeight - 30);
    //         },
    //         toggleActions: "play reverse none reverse",
    //         toggleClass: { targets: e, className: "active" },
    //         onToggle: function () {
    //             $(".menu .scroll-to").removeClass("active"), "" != e.id && $('.menu .scroll-to[href*="#' + e.id + '"]').addClass("active");
    //         },
    //     });
    // });

    // document.querySelectorAll('.scroll-to').forEach((e) => {
    //     const target = e.getAttribute('href');
    //     const targetEl = document.querySelector(target);
    //     // const targetRect = targetEl.getBoundingClientRect();


    //     var offset = gsap.getProperty("#smooth-content", "y");
    //     var position = jQuery(target).get(0).getBoundingClientRect().top - offset;


    //     e.addEventListener('click', (e) => {
    //         e.preventDefault();

    //         gsap.to(window, {
    //             scrollTo: position,
    //             ease: "power4",
    //             duration: 0.1,
    //             onToggle: function () {
    //                 console.log('toggle');
    //                 remove_is_active();
    //                 if (targetEl.id != "") $('.menu .scroll-to[href*="#' + targetEl.id + '"]').addClass("active");
    //             },
    //             onLeaveBack: function () {
    //                 console.log('leave back');
    //                 remove_is_active();
    //                 if (targetEl.id != "") $('.menu .scroll-to[href*="#' + targetEl.id + '"]').addClass("active");
    //             },
    //             onLeave: function () {
    //                 console.log('leave');
    //                 remove_is_active();
    //                 if (targetEl.id != "") $('.menu .scroll-to[href*="#' + targetEl.id + '"]').addClass("active");
    //             },
    //             overwrite: !0,
    //         });
    //     });



    // });

});



/*
 * Scroll animatsiyalari — asl shablondagi GSAP ScrollTrigger effekti
 * (yo'nalishli fade/slide). Bu yerda IntersectionObserver bilan amalga
 * oshirilgan: ishonchli, yengil va JS ishlamasa kontent baribir ko'rinadi.
 * Vizual natija bir xil: elementlar pastdan/yondan suzib, xiralashib chiqadi
 * va tepaga qaytганda yana yashiriladi (data-animation atributiga qarab).
 * CSS holatlari custom.css ichida (`.js .scroll-animation` ...).
 */
var _scroll_animations_started = false;

function scroll_animations() {
    if (_scroll_animations_started) return;
    var els = document.querySelectorAll(".scroll-animation");
    if (!els.length) return;
    _scroll_animations_started = true;

    if (!("IntersectionObserver" in window)) {
        els.forEach(function(el) { el.classList.add("in-view"); });
        return;
    }

    var io = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add("in-view");
            } else if (entry.boundingClientRect.top > 0) {
                // faqat pastga chiqib ketganda (yuqoriga scroll qilinganda) qайta yashiramiz
                entry.target.classList.remove("in-view");
            }
        });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });

    els.forEach(function(el) { io.observe(el); });

    // Qo'shimcha kafolat: IntersectionObserver ishlamay qolsa ham (masalan
    // ba'zi brauzer holatlarida) — scroll/resize/timer orqali ekrandagi
    // elementlarni ko'rsatamiz.
    function reveal_in_view() {
        var vh = window.innerHeight || document.documentElement.clientHeight;
        els.forEach(function(el) {
            if (el.classList.contains("in-view")) return;
            var b = el.getBoundingClientRect();
            if (b.top < vh * 0.94 && b.bottom > 0) el.classList.add("in-view");
        });
    }
    var _rv_t;
    window.addEventListener("scroll", function() {
        clearTimeout(_rv_t);
        _rv_t = setTimeout(reveal_in_view, 100);
    }, { passive: true });
    window.addEventListener("resize", reveal_in_view, { passive: true });
    document.addEventListener("visibilitychange", function() {
        if (!document.hidden) reveal_in_view();
    });
    setTimeout(reveal_in_view, 1200);
    setTimeout(reveal_in_view, 3500);

    // Oxirgi kafolat: 7s dan keyin ekrandagi elementlarning yarmidan ko'pi
    // hali ko'rinmagan bo'lsa — animatsiya tizimi ishlamayapti deb hisoblab,
    // barcha elementlarni doimiy ko'rsatamiz (kontent hech qachon yashirin
    // qolmasin).
    setTimeout(function() {
        var vh = window.innerHeight || document.documentElement.clientHeight;
        var inViewport = [], shown = 0;
        els.forEach(function(el) {
            var b = el.getBoundingClientRect();
            if (b.top < vh && b.bottom > 0) {
                inViewport.push(el);
                if (el.classList.contains("in-view")) shown++;
            }
        });
        if (inViewport.length && shown < inViewport.length * 0.5) {
            io.disconnect();
            els.forEach(function(el) { el.classList.add("in-view"); });
        }
    }, 7000);
}

$(function() { scroll_animations(); });
$(window).on("load", function() { scroll_animations(); });