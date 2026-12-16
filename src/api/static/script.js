const storeSelect = document.getElementById("store");
const productSelect = document.getElementById("product");
const startDateInput = document.getElementById("start-date");
const endDateInput = document.getElementById("end-date");
const forecastButton = document.getElementById("forecast-button");
const downloadButton = document.getElementById("download-button");
const message = document.getElementById("message");
const results = document.getElementById("results");

const totalSalesElement = document.getElementById("total-sales");
const averageSalesElement = document.getElementById("average-sales");
const maxSalesElement = document.getElementById("max-sales");
const minSalesElement = document.getElementById("min-sales");

let forecastChart = null;
let currentForecasts = [];

function formatNumber(number) {
    return number.toLocaleString("tr-TR", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

function showMessage(text, type) {
    message.textContent = text;
    message.className = type + "-message";
}

function clearResults() {
    currentForecasts = [];

    results.innerHTML = "<p>Gösterilecek tahmin bulunmuyor.</p>";

    totalSalesElement.textContent = "-";
    averageSalesElement.textContent = "-";
    maxSalesElement.textContent = "-";
    minSalesElement.textContent = "-";

    downloadButton.disabled = true;

    if (forecastChart !== null) {
        forecastChart.destroy();
        forecastChart = null;
    }
}

document.addEventListener("DOMContentLoaded", function () {
    loadForecastPeriod();
    loadStores();
});

async function loadForecastPeriod() {
    try {
        const response = await fetch("/api/forecast-period");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        const minDate = data.forecast_start_date;
        const maxDate = data.forecast_end_date;

        startDateInput.min = minDate;
        startDateInput.max = maxDate;
        endDateInput.min = minDate;
        endDateInput.max = maxDate;

        startDateInput.value = minDate;
        endDateInput.value = maxDate;

    } catch (error) {
        showMessage("Tahmin dönemi yüklenemedi: " + error.message, "error");
    }
}

async function loadStores() {
    try {
        const response = await fetch("/api/stores");
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        data.stores.forEach(function (storeId) {
            const option = document.createElement("option");

            option.value = storeId;
            option.textContent = "Mağaza " + storeId;

            storeSelect.appendChild(option);
        });

    } catch (error) {
        showMessage("Mağazalar yüklenemedi: " + error.message, "error");
    }
}

storeSelect.addEventListener("change", async function () {
    const storeId = storeSelect.value;

    clearResults();
    message.textContent = "";

    productSelect.innerHTML = '<option value="">Ürün seçiniz</option>';
    productSelect.disabled = true;

    if (!storeId) {
        return;
    }

    try {
        const response = await fetch("/api/products?store_id=" + storeId);
        const data = await response.json();

        if (storeSelect.value !== storeId) {
            return;
        }

        if (!response.ok) {
            throw new Error(data.error);
        }

        data.products.forEach(function (productId) {
            const option = document.createElement("option");

            option.value = productId;
            option.textContent = "Ürün " + productId;

            productSelect.appendChild(option);
        });

        productSelect.disabled = false;

    } catch (error) {
        if (storeSelect.value === storeId) {
            showMessage("Ürünler yüklenemedi: " + error.message, "error");
        }
    }
});

productSelect.addEventListener("change", clearResults);
startDateInput.addEventListener("change", clearResults);
endDateInput.addEventListener("change", clearResults);

forecastButton.addEventListener("click", async function () {
    clearResults();

    const storeId = storeSelect.value;
    const productId = productSelect.value;
    const startDate = startDateInput.value;
    const endDate = endDateInput.value;

    if (!storeId || !productId || !startDate || !endDate) {
        showMessage("Lütfen bütün alanları doldurunuz.", "error");
        return;
    }

    if (startDate > endDate) {
        showMessage("Başlangıç tarihi bitiş tarihinden sonra olamaz.", "error");
        return;
    }

    if (
        startDate < startDateInput.min ||
        endDate > endDateInput.max
    ) {
        showMessage("Seçilen tarihler tahmin döneminin dışında.", "error");
        return;
    }

    try {
        forecastButton.disabled = true;
        storeSelect.disabled = true;
        productSelect.disabled = true;
        startDateInput.disabled = true;
        endDateInput.disabled = true;

        showMessage("Tahminler getiriliyor...", "info");

        const url =
            "/api/forecasts?" +
            "store_id=" + storeId +
            "&product_id=" + productId +
            "&start_date=" + startDate +
            "&end_date=" + endDate;

        const response = await fetch(url);
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error);
        }

        if (data.forecasts.length === 0) {
            showMessage("Bu tarih aralığında tahmin bulunamadı.", "error");
            return;
        }

        currentForecasts = data.forecasts;

        displaySummary(currentForecasts);
        displayForecasts(currentForecasts);
        displayChart(currentForecasts);

        downloadButton.disabled = false;

        showMessage(
            data.count + " günlük tahmin başarıyla getirildi.",
            "success"
        );

    } catch (error) {
        clearResults();
        showMessage("Hata: " + error.message, "error");

    } finally {
        forecastButton.disabled = false;
        storeSelect.disabled = false;
        productSelect.disabled = false;
        startDateInput.disabled = false;
        endDateInput.disabled = false;
    }
});

function displaySummary(forecasts) {
    if (forecasts.length === 0) {
        return;
    }

    const quantities = forecasts.map(function (forecast) {
        return forecast.predicted_quantity;
    });

    const total = quantities.reduce(function (sum, quantity) {
        return sum + quantity;
    }, 0);

    const average = total / quantities.length;
    const maximum = Math.max(...quantities);
    const minimum = Math.min(...quantities);

    totalSalesElement.textContent = formatNumber(total);
    averageSalesElement.textContent = formatNumber(average);
    maxSalesElement.textContent = formatNumber(maximum);
    minSalesElement.textContent = formatNumber(minimum);
}

function displayForecasts(forecasts) {
    let tableHTML = `
        <table>
            <thead>
                <tr>
                    <th>Tarih</th>
                    <th>Mağaza</th>
                    <th>Ürün</th>
                    <th>Tahmini Satış</th>
                </tr>
            </thead>
            <tbody>
    `;

    forecasts.forEach(function (forecast) {
        tableHTML += `
            <tr>
                <td>${forecast.forecast_date}</td>
                <td>${forecast.store_id}</td>
                <td>${forecast.product_id}</td>
                <td>${formatNumber(forecast.predicted_quantity)}</td>
            </tr>
        `;
    });

    tableHTML += `
            </tbody>
        </table>
    `;

    results.innerHTML = tableHTML;
}

function displayChart(forecasts) {
    const chartElement = document.getElementById("forecast-chart");

    if (forecastChart !== null) {
        forecastChart.destroy();
    }

    const dates = forecasts.map(function (forecast) {
        return forecast.forecast_date;
    });

    const quantities = forecasts.map(function (forecast) {
        return forecast.predicted_quantity;
    });

    forecastChart = new Chart(chartElement, {
        type: "line",
        data: {
            labels: dates,
            datasets: [{
                label: "Tahmini Satış Miktarı",
                data: quantities,
                borderColor: "#2563eb",
                borderWidth: 2,
                tension: 0.3,
                fill: false
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true
                }
            },
            scales: {
                x: {
                    title: {
                        display: true,
                        text: "Tarih"
                    }
                },
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: "Tahmini Satış Miktarı"
                    }
                }
            }
        }
    });
}

downloadButton.addEventListener("click", function () {
    if (currentForecasts.length === 0) {
        return;
    }

    let csvContent = "Tarih;Magaza;Urun;Tahmini Satis\n";

    currentForecasts.forEach(function (forecast) {
        const quantity = forecast.predicted_quantity
            .toFixed(2)
            .replace(".", ",");

        csvContent +=
            forecast.forecast_date + ";" +
            forecast.store_id + ";" +
            forecast.product_id + ";" +
            quantity + "\n";
    });

    const blob = new Blob(
        ["\uFEFF" + csvContent],
        { type: "text/csv;charset=utf-8;" }
    );

    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");

    link.href = url;

    link.download =
        "SmartStock_Tahmin_Magaza_" +
        currentForecasts[0].store_id +
        "_Urun_" +
        currentForecasts[0].product_id +
        ".csv";

    document.body.appendChild(link);
    link.click();
    link.remove();

    URL.revokeObjectURL(url);
});