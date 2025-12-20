from playwright.sync_api import Playwright, sync_playwright

def run(playwright: Playwright):
    navigateurs = ["firefox", "chromium", "webkit"]
    url = "https://www.ummto.dz/"

    # Appareils mobiles à émuler dans Chromium
    appareils_mobiles = ["iPhone 12", "Pixel 5"]

    for nom_navigateur in navigateurs:
        if nom_navigateur == "chromium":
            # Chromium mobile
            for nom_appareil in appareils_mobiles:
                appareil = playwright.devices[nom_appareil]
                navigateur = playwright.chromium.launch(headless=False)
                contexte = navigateur.new_context(**appareil)
                page = contexte.new_page()
                
                # Affichage des messages console
                page.on("console", lambda msg: print(f"[{nom_navigateur} {nom_appareil} console] {msg.type}: {msg.text}"))
                
                # Navigation vers l'URL
                page.goto(url)
                
                # Interactions sur la page
                page.locator("html").click()
                page.get_by_role("button", name="U").click()
                page.get_by_role("searchbox", name="Rechercher:").fill("informatique")
                page.get_by_role("searchbox", name="Rechercher:").press("Enter")
                page.get_by_label("Language").select_option("fr|en")
                page.get_by_role("link", name="Mouloud Mammeri University of").first.click()
                
                contexte.close()
                navigateur.close()
        else:
            # Firefox & WebKit uniquement sur desktop
            navigateur = getattr(playwright, nom_navigateur).launch(headless=False)
            contexte = navigateur.new_context()
            page = contexte.new_page()
            
            # Affichage des messages console
            page.on("console", lambda msg: print(f"[{nom_navigateur} desktop console] {msg.type}: {msg.text}"))
            
            # Navigation vers l'URL
            page.goto(url)
            
            # Interactions sur la page
            page.locator("html").click()
            page.get_by_role("button", name="U").click()
            page.get_by_role("searchbox", name="Rechercher:").fill("informatique")
            page.get_by_role("searchbox", name="Rechercher:").press("Enter")
            page.get_by_label("Language").select_option("fr|en")
            page.get_by_role("link", name="Mouloud Mammeri University of").first.click()
            
            contexte.close()
            navigateur.close()

with sync_playwright() as playwright:
    run(playwright)
