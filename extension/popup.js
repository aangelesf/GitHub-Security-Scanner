let repositoryUrl = null;


async function detectRepository() {
    const [tab] = await browser.tabs.query({
        active: true,
        currentWindow: true
    });

    const repositoryName =
        document.getElementById("repository-name");

    const scanButton =
        document.getElementById("scan-button");

    const status =
        document.getElementById("status");


    if (!tab || !tab.url) {
        repositoryName.textContent =
            "Unable to access current page";

        status.textContent =
            "Open a GitHub repository first.";

        return;
    }


    try {
        const url = new URL(tab.url);


        if (url.hostname !== "github.com") {
            repositoryName.textContent =
                "Not a GitHub repository";

            status.textContent =
                "Open a repository on GitHub to scan it.";

            return;
        }


        const parts = url.pathname
            .split("/")
            .filter(Boolean);


        if (parts.length < 2) {
            repositoryName.textContent =
                "No repository detected";

            status.textContent =
                "Open a GitHub repository first.";

            return;
        }


        const owner = parts[0];
        const repository = parts[1];


        repositoryUrl =
            `https://github.com/${owner}/${repository}`;


        repositoryName.textContent =
            `${owner}/${repository}`;


        scanButton.disabled = false;


        status.textContent =
            "Repository detected. Ready to scan.";
    }

    catch (error) {
        repositoryName.textContent =
            "Unable to detect repository";

        status.textContent =
            "An unexpected error occurred.";

        console.error(error);
    }
}


async function scanRepository() {
    const scanButton =
        document.getElementById("scan-button");

    const status =
        document.getElementById("status");

    const results =
        document.getElementById("results");

    const filesScanned =
        document.getElementById("files-scanned");

    const findingsCount =
        document.getElementById("findings-count");

    const scanOutput =
        document.getElementById("scan-output");


    if (!repositoryUrl) {
        status.textContent =
            "No repository selected.";

        return;
    }


    scanButton.disabled = true;

    scanButton.textContent =
        "Scanning...";

    status.textContent =
        "Downloading and scanning repository...";

    results.classList.add(
        "hidden"
    );


    try {
        const data =
            await browser.runtime.sendNativeMessage(
                "com.aangeles.github_security_scanner",
                {
                    repository: repositoryUrl
                }
            );


        if (!data) {
            throw new Error(
                "No response from scanner."
            );
        }


        if (data.error) {
            throw new Error(
                data.error
            );
        }


        filesScanned.textContent =
            data.files_scanned;

        findingsCount.textContent =
            data.vulnerabilities_found;


        if (data.files_scanned === 0) {
            scanOutput.textContent =
                "No supported C source or header files found.";
        }

        else if (
            data.vulnerabilities_found === 0
        ) {
            scanOutput.textContent =
                "No vulnerabilities detected.";
        }

        else {
            scanOutput.textContent =
                data.output;
        }


        results.classList.remove(
            "hidden"
        );


        status.textContent =
            "Scan complete.";
    }

    catch (error) {
        status.textContent =
            "Unable to scan repository.";

        scanOutput.textContent =
            error.message;

        results.classList.remove(
            "hidden"
        );

        console.error(error);
    }

    finally {
        scanButton.disabled = false;

        scanButton.textContent =
            "Scan Repository";
    }
}


document
    .getElementById("scan-button")
    .addEventListener(
        "click",
        scanRepository
    );


detectRepository();