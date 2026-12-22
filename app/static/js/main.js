const formulario = document.getElementById("formConsulta");
const sucursal = document.getElementById("sucursal");
const codigo = document.getElementById("codigo");

const resultado = document.getElementById("resultado");
const mensaje = document.getElementById("mensaje");

const btnConsultar = document.getElementById("btnConsultar");
const btnLimpiar = document.getElementById("btnLimpiar");
const btnCopiar = document.getElementById("btnCopiar");

let consultaActual = null;


function limpiarResultado() {
    if (consultaActual) {
        consultaActual.abort();
        consultaActual = null;
    }

    resultado.hidden = true;
    mensaje.hidden = true;
    btnConsultar.disabled = false;
    btnConsultar.textContent = "Consultar PLU";
}


formulario.addEventListener("submit", async function (event) {

    event.preventDefault();

    const sucursalSeleccionada = sucursal.value;
    const codigoIngresado = codigo.value.trim();

    limpiarResultado();

    if (!sucursalSeleccionada) {
        mostrarMensaje("Seleccione una sucursal.", true);
        return;
    }

    if (!/^[0-9]{1,6}$/.test(codigoIngresado)) {
        mostrarMensaje("Ingrese un código válido.", true);
        return;
    }

    const controlador = new AbortController();
    consultaActual = controlador;

    btnConsultar.disabled = true;
    btnConsultar.textContent = "Consultando...";

    mostrarMensaje("Consultando base de datos...");

    try {

        const respuesta = await fetch(
            `/api/plu/${encodeURIComponent(sucursalSeleccionada)}/${encodeURIComponent(codigoIngresado)}`,
            { signal: controlador.signal }
        );

        const datos = await respuesta.json();

        if (consultaActual !== controlador) return;

        if (!respuesta.ok || !datos.success) {
            mostrarMensaje(
                datos.message || "No se pudo realizar la consulta.",
                true
            );
            return;
        }

        if (!datos.resultados?.length) {
            mostrarMensaje("Código no encontrado.", true);
            return;
        }

        const plus = datos.resultados.map(fila => fila.plu);

        document.getElementById("pluResultado")
            .textContent = plus.join(", ");

        document.getElementById("sucursalResultado")
            .textContent = datos.sucursal;

        document.getElementById("codigoResultado")
            .textContent = datos.resultados[0].nroplu;

        mensaje.hidden = true;
        resultado.hidden = false;

    } catch (error) {

        if (error.name === "AbortError") return;

        if (consultaActual === controlador) {
            mostrarMensaje(
                "No se pudo establecer comunicación con el servidor.",
                true
            );
        }

    } finally {

        if (consultaActual === controlador) {
            consultaActual = null;
            btnConsultar.disabled = false;
            btnConsultar.textContent = "Consultar PLU";
        }
    }
});


function mostrarMensaje(texto, error = false) {

    mensaje.textContent = texto;
    mensaje.className = error ? "mensaje error" : "mensaje";
    mensaje.hidden = false;
}


btnLimpiar.addEventListener("click", function () {

    limpiarResultado();
    codigo.value = "";
    codigo.focus();
});


sucursal.addEventListener("change", limpiarResultado);

codigo.addEventListener("input", limpiarResultado);


btnCopiar.addEventListener("click", async function () {

    const plu = document.getElementById("pluResultado").textContent;

    try {

        await navigator.clipboard.writeText(plu);

        btnCopiar.textContent = "Copiado";

        setTimeout(() => {
            btnCopiar.textContent = "Copiar PLU";
        }, 1500);

    } catch (error) {

        mostrarMensaje(
            "No se pudo copiar automáticamente el PLU.",
            true
        );
    }
});