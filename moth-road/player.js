(() => {
    'use strict';

    const canvas = document.getElementById('game');
    const message = document.getElementById('message');
    const status = document.getElementById('status');
    const progress = document.getElementById('progress');
    const retry = document.getElementById('retry');
    const fullscreen = document.getElementById('fullscreen');

    function stop(text, label = 'Try again') {
        if (document.fullscreenElement) document.exitFullscreen().catch(() => {});
        canvas.hidden = fullscreen.hidden = progress.hidden = true;
        message.hidden = retry.hidden = false;
        status.textContent = text;
        retry.textContent = label;
        retry.focus();
    }

    async function play() {
        if (!window.Engine) {
            stop('The game engine could not be downloaded. Check your connection.');
            return;
        }
        if (!Engine.isWebGLAvailable(2)) {
            stop('Browser play needs WebGL 2. Try a browser with hardware acceleration enabled.');
            return;
        }
        const {engine, wasmBytes, pack, packBytes} = canvas.dataset;
        const game = new Engine({
            canvas,
            executable: 'MothRoad',
            canvasResizePolicy: 0,
            persistentPaths: [],
            fileSizes: { [engine + '.wasm']: Number(wasmBytes), [pack]: Number(packBytes) },
            onProgress(loaded, total) {
                if (total > 0) progress.value = Math.min(1, loaded / total);
            },
            onExit(code) {
                if (code) stop('The game stopped unexpectedly.');
                else stop('The game has closed.', 'Play again');
            }
        });

        status.textContent = 'Loading the game…';
        progress.hidden = false;
        // The engine resolves its audio worklets beside the WASM on the media host.
        // The virtual file system only ever sees a local file name for the pack.
        // In Godot 4.6 init() alone can stay pending after a failed WASM fetch.
        // Observe the loader's rejection before handing the response to init().
        const runtime = Engine.load(engine, Number(wasmBytes)).then(() => game.init(engine));
        await Promise.all([runtime, game.preloadFile(pack, 'MothRoad.pck')]);
        status.textContent = 'Starting the game…';
        await game.start({args: ['--main-pack', 'MothRoad.pck']});
        message.hidden = true;
        canvas.hidden = false;
        fullscreen.hidden = !document.fullscreenEnabled;
        canvas.focus({ focusVisible: false });
    }

    async function toggleFullscreen() {
        try {
            if (document.fullscreenElement) await document.exitFullscreen();
            else await canvas.parentElement.requestFullscreen();
        } catch {
            fullscreen.hidden = true;
        }
        canvas.focus({ focusVisible: false });
    }

    // Leave Tab to the browser so players can always reach the return link.
    canvas.addEventListener('keydown', event => {
        if (event.key === 'Tab') event.stopImmediatePropagation();
        if (event.key === 'F1') event.preventDefault();
        if (event.key === 'F11' && document.fullscreenEnabled) {
            event.preventDefault();
            event.stopImmediatePropagation();
            if (!event.repeat) toggleFullscreen();
        }
    }, true);
    canvas.addEventListener('contextmenu', event => event.preventDefault());
    fullscreen.addEventListener('click', toggleFullscreen);
    play().catch(error => {
        console.error(error);
        stop('The game could not start. Check your connection or try the Windows download.');
    });
})();
