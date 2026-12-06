(() => {
  const filters = document.querySelector('.filters');
  if (filters) {
    const items = [...document.querySelectorAll('.directory-item')];
    const buttons = [...filters.querySelectorAll('[data-filter]')];
    const status = filters.querySelector('#filter-count');
    filters.hidden = false;
    const filter = key => {
      buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === key)));
      let visible = 0;
      for(const item of items) {
        item.hidden = key !== 'all' && key !== item.dataset.category;
        if(!item.hidden) visible++;
      }
      status.textContent = visible + (visible === 1 ? ' project' : ' projects');
      window.ScrollTrigger?.refresh();
    };
    for(const button of buttons) button.addEventListener('click', () => filter(button.dataset.filter));
    filter('all');
  }
  const input = document.querySelector('#scale');
  const value = document.querySelector('#scale-value');
  const pattern = document.querySelector('#pattern');
  input?.addEventListener('input', () => {
    pattern.style.transform = 'scale(' + (Number(input.value) / 100) + ')';
    value.value = input.value + '%';
  });
  if (!window.gsap || !window.ScrollTrigger) return;
  const {gsap, ScrollTrigger} = window;
  gsap.registerPlugin(ScrollTrigger);
  const systemPref = matchMedia('(prefers-reduced-motion: reduce)');
  const wide = matchMedia('(min-width: 761px) and (pointer: fine)');
  const motion = document.querySelector('#motion');
  let saved = false;
  try { saved = localStorage.getItem('srp-motion') === 'off'; } catch {}
  let paused = systemPref.matches || saved;
  let renderedOnce = false;
  let context, smooth, hoverDisposers = [];
  function clear() {
    for (const dispose of hoverDisposers) dispose();
    hoverDisposers = [];
    context?.revert();
    context = null;
    smooth?.destroy();
    smooth = null;
    delete document.documentElement.dataset.smooth;
  }
  function setup() {
    clear();
    motion.setAttribute('aria-pressed', String(paused));
    document.documentElement.dataset.motion = paused ? 'off' : 'on';
    if (paused) return;
    if (window.LocomotiveScroll && wide.matches) {
      try {
        smooth = new window.LocomotiveScroll({
          lenisOptions: {lerp: .10, smoothWheel: true, anchors: false},
          scrollCallback: () => ScrollTrigger.update()
        });
        document.documentElement.dataset.smooth = 'locomotive';
      } catch (error) { console.warn('Using native scrolling.', error); }
    }
    context = gsap.context(() => {
      if (!renderedOnce && scrollY < 50 && document.querySelector('.hero-line')) {
        gsap.timeline({defaults: {ease: 'power4.out'}})
          .from('.hero-line', {yPercent: 116, skewY: 4, duration: 1.05, stagger: .11}, 0)
          .from('.knot-wrap',{scale: .76, rotate: -24, opacity: 0, duration: 1.45}, .05)
          .from('.hero-label,.hero-bottom',{y: 15, opacity: 0, duration: .65, stagger: .09}, .25);
      }
      gsap.to('.reading', {scaleX:1,ease:'none',scrollTrigger:{start:'top top',end:'max',scrub:true}});
      if(document.querySelector('.knot')) gsap.to('.knot',{yPercent:16,rotation:26,scale:1.065,ease:'none',scrollTrigger:{trigger:'.hero',start:'top top',end:'bottom top',scrub:true}});
      if(document.querySelector('.tape-track')) gsap.to('.tape-track',{xPercent:-19,ease:'none',scrollTrigger:{trigger:'.tape',start:'top bottom',end:'bottom top',scrub:true}});
      gsap.utils.toArray('.project').forEach(project => {
        const visual = project.querySelector('.visual-depth');
        const word = project.querySelector('.poster-word');
        if (visual) gsap.fromTo(visual,{y:35,scale:.92},{y:-21,scale:1.03,ease:'none',scrollTrigger:{trigger:project,start:'top bottom',end:'bottom top',scrub:true}});
        if (word) gsap.fromTo(word,{xPercent:6},{xPercent:-8,ease:'none',scrollTrigger:{trigger:project,start:'top bottom',end:'bottom top',scrub:true}});
        gsap.from(project.querySelector('.project-copy'),{y:20,opacity:.45,duration:.6,ease:'power2.out',scrollTrigger:{trigger:project.querySelector('.project-copy'),start:'top 96%',once:true}});
      });
      if(document.querySelector('.about h2')) gsap.from('.about h2',{y:34,opacity:.4,duration:.75,ease:'power3.out',scrollTrigger:{trigger:'.about',start:'top 82%',once:true}});
      if(document.querySelector('.subhero h1') && scrollY < 40) {
        gsap.from('.subhero h1,.sublead',{y:20,opacity:0,duration:.6,stagger:.11,ease:'power3.out'});
      }
      gsap.utils.toArray('.cover-art').forEach(image => {
        gsap.fromTo(image,{yPercent:2.1},{yPercent:-2.1,ease:'none',scrollTrigger:{trigger:image.parentElement,start:'top bottom',end:'bottom top',scrub:true}});
      });
      gsap.utils.toArray('.anim-in').forEach(el => {
        gsap.from(el,{y:18,opacity:.73,duration:.45,ease:'power2.out',scrollTrigger:{trigger:el,start:'top 93%',once:true}});
      });
      if (wide.matches && document.querySelector('.magnet')) {
        const el = document.querySelector('.magnet');
        const qx = gsap.quickTo(el, 'x',{duration:.3,ease:'power2.out'});
        const qy = gsap.quickTo(el, 'y',{duration:.3,ease:'power2.out'});
        const move = e => {const r=el.getBoundingClientRect(); qx((e.clientX-r.left-r.width/2)*.22);qy((e.clientY-r.top-r.height/2)*.22);};
        const leave = () => {qx(0);qy(0);};
        el.addEventListener('pointermove',move);
        el.addEventListener('pointerleave',leave);
        hoverDisposers.push(() => {el.removeEventListener('pointermove',move);el.removeEventListener('pointerleave',leave);gsap.killTweensOf(el);gsap.set(el,{clearProps:'transform'});});
      }
    });
    renderedOnce = true;
    ScrollTrigger.refresh();
  }
  motion.hidden = false;
  motion.addEventListener('click', () => {paused = !paused; try { localStorage.setItem('srp-motion',paused ? 'off' : 'on'); } catch {} setup();});
  systemPref.addEventListener('change', e => {paused=e.matches;setup();});
  wide.addEventListener('change', () => {if(!paused)setup();});
  setup();
  document.fonts?.ready.then(() => { if(!paused) ScrollTrigger.refresh(); });
})();
