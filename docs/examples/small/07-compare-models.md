# 07 — Compare two models

> Compare **BIOMD0000000206** and **BIOMD0000000064** metadata and SBML structure.

# Example — 07 — Compare two models

**Category:** Small (direct tool, no AI) · **Script:** [`examples/small/07_compare_models.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/small/07_compare_models.py)

Compare **BIOMD0000000206** and **BIOMD0000000064** metadata and SBML structure.

## How to run

```bash
pip install praisonai-bio
python examples/small/07_compare_models.py
```

## Example code

### Full script (examples/small/07_compare_models.py)

```python
import praisonai_bio
print(praisonai_bio.compare_models.run(model_id_a="BIOMD0000000206", model_id_b="BIOMD0000000064"))
```

### Minimal (examples/minimal/compare_models.py)

```python
import praisonai_bio
print(praisonai_bio.compare_models.run(model_id_a="BIOMD0000000206", model_id_b="BIOMD0000000064"))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

**Expand full output (95,556 bytes)**

```text
{
  "model_a": {
    "id": "BIOMD0000000206",
    "summary": "\n\n\n\n<!doctype html>\n\n\n\n\n\n\n\n\n\n\n\n\n<!-- paulirish.com/2008/conditional-stylesheets-vs-css-hacks-answer-neither/ -->\n<!--[if lt IE 7]> <html class=\"no-js ie6 oldie\" lang=\"en\"> <![endif]-->\n<!--[if IE 7]>    <html class=\"no-js ie7 oldie\" lang=\"en\"> <![endif]-->\n<!--[if IE 8]>    <html class=\"no-js ie8 oldie\" lang=\"en\"> <![endif]-->\n<!-- Consider adding an manifest.appcache: h5bp.com/d/Offline -->\n<!--[if gt IE 8]> <html class=\"no-js\" lang=\"en\"> <![endif]-->\n\n<html lang=\"en\">\n<head>\n    \n\n\n\n\n\n\n<meta charset=\"utf-8\">\n<!-- Use the .htaccess and remove these lines to avoid edge case issues.\n   More info: h5bp.com/b/378 -->\n<!-- Not yet implemented -->\n<meta http-equiv=\"X-UA-Compatible\" content=\"IE=edge,chrome=1\">\n<!-- Describe what this page is about -->\n<meta name=\"description\" content=\"BioModels is a repository of freely-available mathematical models of biological and biomedical systems. It hosts a vast selection of physiologically and pharmaceutically\nrelevant mechanistic models in standard formats.\"/>\n<meta name=\"keywords\" content=\"BioModels Database, biomodels, systems biology, bioinformatics, computational\n    modelling, systems modelling, model repository, model database, SBML, PharmML, COMBINE Archive, OMEX,\n    public domain\">\n<meta name=\"author\" content=\"BioModels\"/>\n<meta name=\"google\" content=\"notranslate\"/>\n<meta name=\"google-site-verification\" content=\"Lw3ylc1DHWxe6umaxo3tA-Dm-QWs5YsG1b1EXIhNmPw\"/>\n<meta name=\"ebi:masthead-color\" content=\"#254146\">\n<meta name=\"ebi:masthead-image\" content=\"//ebi.emblstatic.net/web_guidelines/EBI-Framework/v1.3/images/backgrounds/embl-ebi-background.jpg\"/>\n\n<!-- Mobile viewport optimized: j.mp/bplateviewport -->\n<meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n\n<!-- Place favicon.ico and apple-touch-icon.png in the root directory: mathiasbynens.be/notes/touch-icons -->\n\n<link rel=\"apple-touch-icon\" sizes=\"57x57\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-57x57.png\">\n<link rel=\"apple-touch-icon\" sizes=\"60x60\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-60x60.png\">\n<link rel=\"apple-touch-icon\" sizes=\"72x72\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-72x72.png\">\n<link rel=\"apple-touch-icon\" sizes=\"76x76\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-76x76.png\">\n<link rel=\"apple-touch-icon\" sizes=\"114x114\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-114x114.png\">\n<link rel=\"apple-touch-icon\" sizes=\"120x120\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-120x120.png\">\n<link rel=\"apple-touch-icon\" sizes=\"144x144\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-144x144.png\">\n<link rel=\"apple-touch-icon\" sizes=\"152x152\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-152x152.png\">\n<link rel=\"apple-touch-icon\" sizes=\"180x180\" href=\"https://www.biomodels.org/images/biomodels/apple-icon-180x180.png\">\n<link rel=\"icon\" type=\"image/png\" sizes=\"192x192\"  href=\"https://www.biomodels.org/images/biomodels/android-icon-192x192.png\">\n<link rel=\"icon\" type=\"image/png\" sizes=\"32x32\" href=\"https://www.biomodels.org/images/biomodels/favicon-32x32.png\">\n<link rel=\"icon\" type=\"image/png\" sizes=\"96x96\" href=\"https://www.biomodels.org/images/biomodels/favicon-96x96.png\">\n<link rel=\"icon\" type=\"image/png\" sizes=\"16x16\" href=\"https://www.biomodels.org/images/biomodels/favicon-16x16.png\">\n<link rel=\"manifest\" href=\"https://www.biomodels.org/images/biomodels/manifest.json\">\n<meta name=\"msapplication-TileColor\" content=\"#ffffff\">\n<meta name=\"msapplication-TileImage\" content=\"https://www.biomodels.org/images/biomodels/ms-icon-144x144.png\">\n<meta name=\"theme-color\" content=\"#ffffff\">\n\n<!-- If you link to any other sites frequently, consider optimising performance with a DNS prefetch -->\n<link rel=\"dns-prefetch\" href=\"https://ebi.emblstatic.net/\" />\n<!-- CSS: implied media=all -->\n<!-- CSS concatenated and minified via ant build script -->\n<link rel=\"stylesheet\" type=\"text/css\"\n      href=\"https://ebi.emblstatic.net/web_guidelines/EBI-Framework/v1.3/css/ebi-global.css\"\n      media=\"none\" onload=\"if(media!=='all') media='all'\">\n<link rel=\"stylesheet\" type=\"text/css\"\n      href=\"https://ebi.emblstatic.net/web_guidelines/EBI-Icon-fonts/v1.3/fonts.css\"\n      media=\"none\" onload=\"if(media!=='all') media='all'\">\n\n<!-- you can replace this with [projectname]-colours.css. See http://frontier.ebi.ac.uk/web/style/colour\nfor details of how to do this -->\n<style>\n    /* You have the option of setting a maximum width for your page, and making sure everything is centered */\n    body {\n        margin: 2px 5px auto;\n    }\n    li.divider {\n        border-top: 1px solid #999;\n    }\n\n    #local-masthead nav ul.menu li:hover {\n        background: rgb(0,124,130);\n    }\n</style>\n<link rel=\"stylesheet\" type=\"text/css\" href=\"/css/common.css\">\n<!-- end CSS-->\n<script src=\"https://code.jquery.com/jquery-1.11.1.min.js\"\n        integrity=\"sha256-VAvG3sHdS5LqTT+5A/aeq/bZGa/Uj04xKxY8KM/w9EE=\" crossorigin=\"anonymous\"></script>\n\n<script src=\"https://code.jquery.com/ui/1.11.4/jquery-ui.min.js\"\n        integrity=\"sha256-xNjb53/rY+WmG+4L6tTl9m6PpqknWZvRt0rO1SRnJzw=\" crossorigin=\"anonymous\"></script>\n\n<title>Login | BioModels</title>\n\n    <script type=\"text/javascript\">\r\n\n        $.appName = \"biomodels\";\n        $.serverUrl = \"https://www.biomodels.org\";\n        var helpHidden=1;\n\n        \n            var helpWidth=-1;\n            var maxWidth=-1;\n            var maxHelpWidth=800;\n            var minHelpWidth=50;\n            var stepWidth=30;\n            var syncResize=0;\n            function adjustWidth(newWidth) {\n                if (syncResize==1) {\n                    var delta= helpWidth - newWidth;\n                    var mainWidth=$(\"#mainframe\" ).width();\n                    if (maxWidth==-1) {\n                        maxWidth=mainWidth;\n                    }\n                    if (maxWidth<(mainWidth+delta)) {\n                        mainWidth=maxWidth;\n                    }\n                    else {\n                        mainWidth+=delta;\n                    }\n                    $( \"#mainframe\" ).width(mainWidth);\n                    helpWidth=newWidth;\n                }\n            }\n\n            function hideHelp() {\n                $( \"#helpPanel\" ).removeClass(\"helpHeightWorkaround\")\n                adjustWidth(0);\n                $( \"#helpPanel\" ).hide();\n                helpHidden=1;\n                helpWidth=-1;\n                $('#toggleHelp').text(\"More about this page\");\n                $('#toggleHelp').attr(\"title\", \"Access help for this page\");\n            }\n\n            function showHelp() {\n                $( \"#helpPanel\" ).addClass(\"helpHeightWorkaround\")\n                helpWidth=-1;\n                $(\"html, body\").animate({ scrollTop: 0 }, \"medium\");\n                $( \"#helpPanel\" ).width(800);\n                    $( \"#helpPanel\" ).show();\n                    adjustWidth(800);\n                    $( \"#helpPanel\" ).position({\n                        my: \"right-1 bottom\",\n                        at: \"right-1 bottom\",\n                        of: \".main-menu\"\n                    });\n                    helpHidden=0;\n                    $('#toggleHelp').text(\"Hide help\");\n                    $('#toggleHelp').attr(\"title\", \"Hide help\");\n                }\n                var isDragged=false;\n        \n        $(function() {\n        \n        \n            $(\"#helpPanel\").resizable({\n                        handles: 'n,e,s,w',\n                        
... (truncated for readability)
```

---

[← Small examples](https://bio.praison.ai/docs/examples/small.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [02 — Model metadata](https://bio.praison.ai/docs/examples/small/model-info.md)
- [05 — Simulate model](https://bio.praison.ai/docs/examples/small/simulate.md)
- [04 — Validate SBML](https://bio.praison.ai/docs/examples/small/validate-sbml.md)
