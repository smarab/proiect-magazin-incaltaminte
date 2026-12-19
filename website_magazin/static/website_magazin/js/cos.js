// LABORATORUL 10 - TASK 1, CERINTA 5: citire cantitati
function citesteCos() {
    return JSON.parse(localStorage.getItem("cos_virtual") || "{}");
}

for (const produs of document.querySelectorAll(".cos-produs")) {

    const id = produs.dataset.id;
    const stoc = Number(produs.dataset.stoc);

    const adauga = produs.querySelector(".adauga");
    const inCos = produs.querySelector(".in-cos");
    const input = produs.querySelector("input");

    // LABORATORUL 10 - TASK 1, CERINTA 10: marcaj cos
    function afiseaza() {
        const cantitate = citesteCos()[id] || 0;

        adauga.hidden = cantitate > 0;
        inCos.hidden = cantitate === 0;
        input.value = cantitate;
    }

    // LABORATORUL 10 - TASK 1, CERINTA 5: actualizare cantitate
    function modifica(cantitate) {
        const cos = citesteCos();

        // LABORATORUL 10 - TASK 1, CERINTA 8: verificare stoc
        if (cantitate > stoc) {
            alert("Stoc disponibil: " + stoc);
            cantitate = Math.min(cos[id] || 0, stoc);
        }

        if (Number.isInteger(cantitate) && cantitate >= 0) {

            // LABORATORUL 10 - TASK 1, CERINTA 6: stergere produs
            if (cantitate === 0) {
                delete cos[id];
            } else {
                cos[id] = cantitate;
            }

            localStorage.setItem("cos_virtual", JSON.stringify(cos));
        }

        if (stoc > 0) {
            afiseaza();
        }
    }

    // LABORATORUL 10 - TASK 1, CERINTA 8: reverificare stoc
    const salvata = citesteCos()[id] || 0;

    if (salvata > stoc) {
        modifica(salvata);
    }

    if (stoc === 0) {
        continue;
    }

    // LABORATORUL 10 - TASK 1, CERINTA 4: adaugare produs
    adauga.onclick = () => modifica(1);

    // LABORATORUL 10 - TASK 1, CERINTA 6: stergere produs
    produs.querySelector(".sterge").onclick = () => modifica(0);

    // LABORATORUL 10 - TASK 1, CERINTA 7: modificare unitara
    produs.querySelector(".plus").onclick = () => modifica(input.valueAsNumber + 1);
    produs.querySelector(".minus").onclick = () => modifica(input.valueAsNumber - 1);

    // LABORATORUL 10 - TASK 1, CERINTA 9: introducere cantitate
    input.onchange = () => modifica(input.valueAsNumber);

    // LABORATORUL 10 - TASK 1, CERINTA 10: actualizare marcaj
    window.addEventListener("storage", afiseaza);
    window.addEventListener("pageshow", afiseaza);
}