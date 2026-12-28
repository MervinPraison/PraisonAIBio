# 02 — Model metadata

> Fetch metadata and curation fields for **BIOMD0000000206**.

# Example — 02 — Model metadata

**Category:** Small (direct tool, no AI) · **Script:** [`examples/small/02_model_info.py`](https://github.com/MervinPraison/PraisonAIBio/blob/main/examples/small/02_model_info.py)

Fetch metadata and curation fields for **BIOMD0000000206**.

## How to run

```bash
pip install praisonai-bio
python examples/small/02_model_info.py
```

## Example code

### Full script (examples/small/02_model_info.py)

```python
import praisonai_bio
print(praisonai_bio.get_modelinfo.run(model_id="BIOMD0000000206"))
```

### Minimal (examples/minimal/info.py)

```python
import praisonai_bio
print(praisonai_bio.get_modelinfo.run(model_id="BIOMD0000000206"))
```

## Tested output

Captured live via `./scripts/capture_example_outputs.sh`.

**Expand full output (45,154 bytes)**

```text
<!doctype html>
<!-- paulirish.com/2008/conditional-stylesheets-vs-css-hacks-answer-neither/ -->
<!--[if lt IE 7]> <html class="no-js ie6 oldie" lang="en"> <![endif]-->
<!--[if IE 7]>    <html class="no-js ie7 oldie" lang="en"> <![endif]-->
<!--[if IE 8]>    <html class="no-js ie8 oldie" lang="en"> <![endif]-->
<!-- Consider adding an manifest.appcache: h5bp.com/d/Offline -->
<!--[if gt IE 8]> <html class="no-js" lang="en"> <![endif]-->
<html lang="en">
<head>
    
<meta charset="utf-8">
<!-- Use the .htaccess and remove these lines to avoid edge case issues.
   More info: h5bp.com/b/378 -->
<!-- Not yet implemented -->
<meta http-equiv="X-UA-Compatible" content="IE=edge,chrome=1">
<!-- Describe what this page is about -->
<meta name="description" content="BioModels is a repository of freely-available mathematical models of biological and biomedical systems. It hosts a vast selection of physiologically and pharmaceutically
relevant mechanistic models in standard formats."/>
<meta name="keywords" content="BioModels Database, biomodels, systems biology, bioinformatics, computational
    modelling, systems modelling, model repository, model database, SBML, PharmML, COMBINE Archive, OMEX,
    public domain">
<meta name="author" content="BioModels"/>
<meta name="google" content="notranslate"/>
<meta name="google-site-verification" content="Lw3ylc1DHWxe6umaxo3tA-Dm-QWs5YsG1b1EXIhNmPw"/>
<meta name="ebi:masthead-color" content="#254146">
<meta name="ebi:masthead-image" content="//ebi.emblstatic.net/web_guidelines/EBI-Framework/v1.3/images/backgrounds/embl-ebi-background.jpg"/>
<!-- Mobile viewport optimized: j.mp/bplateviewport -->
<meta name="viewport" content="width=device-width,initial-scale=1">
<!-- Place favicon.ico and apple-touch-icon.png in the root directory: mathiasbynens.be/notes/touch-icons -->
<link rel="apple-touch-icon" sizes="57x57" href="https://www.biomodels.org/images/biomodels/apple-icon-57x57.png">
<link rel="apple-touch-icon" sizes="60x60" href="https://www.biomodels.org/images/biomodels/apple-icon-60x60.png">
<link rel="apple-touch-icon" sizes="72x72" href="https://www.biomodels.org/images/biomodels/apple-icon-72x72.png">
<link rel="apple-touch-icon" sizes="76x76" href="https://www.biomodels.org/images/biomodels/apple-icon-76x76.png">
<link rel="apple-touch-icon" sizes="114x114" href="https://www.biomodels.org/images/biomodels/apple-icon-114x114.png">
<link rel="apple-touch-icon" sizes="120x120" href="https://www.biomodels.org/images/biomodels/apple-icon-120x120.png">
<link rel="apple-touch-icon" sizes="144x144" href="https://www.biomodels.org/images/biomodels/apple-icon-144x144.png">
<link rel="apple-touch-icon" sizes="152x152" href="https://www.biomodels.org/images/biomodels/apple-icon-152x152.png">
<link rel="apple-touch-icon" sizes="180x180" href="https://www.biomodels.org/images/biomodels/apple-icon-180x180.png">
<link rel="icon" type="image/png" sizes="192x192"  href="https://www.biomodels.org/images/biomodels/android-icon-192x192.png">
<link rel="icon" type="image/png" sizes="32x32" href="https://www.biomodels.org/images/biomodels/favicon-32x32.png">
<link rel="icon" type="image/png" sizes="96x96" href="https://www.biomodels.org/images/biomodels/favicon-96x96.png">
<link rel="icon" type="image/png" sizes="16x16" href="https://www.biomodels.org/images/biomodels/favicon-16x16.png">
<link rel="manifest" href="https://www.biomodels.org/images/biomodels/manifest.json">
<meta name="msapplication-TileColor" content="#ffffff">
<meta name="msapplication-TileImage" content="https://www.biomodels.org/images/biomodels/ms-icon-144x144.png">
<meta name="theme-color" content="#ffffff">
<!-- If you link to any other sites frequently, consider optimising performance with a DNS prefetch -->
<link rel="dns-prefetch" href="https://ebi.emblstatic.net/" />
<!-- CSS: implied media=all -->
<!-- CSS concatenated and minified via ant build script -->
<link rel="stylesheet" type="text/css"
      href="https://ebi.emblstatic.net/web_guidelines/EBI-Framework/v1.3/css/ebi-global.css"
      media="none" onload="if(media!=='all') media='all'">
<link rel="stylesheet" type="text/css"
      href="https://ebi.emblstatic.net/web_guidelines/EBI-Icon-fonts/v1.3/fonts.css"
      media="none" onload="if(media!=='all') media='all'">
<!-- you can replace this with [projectname]-colours.css. See http://frontier.ebi.ac.uk/web/style/colour
for details of how to do this -->
<style>
    /* You have the option of setting a maximum width for your page, and making sure everything is centered */
    body {
        margin: 2px 5px auto;
    }
    li.divider {
        border-top: 1px solid #999;
    }
    #local-masthead nav ul.menu li:hover {
        background: rgb(0,124,130);
    }
</style>
<link rel="stylesheet" type="text/css" href="/css/common.css">
<!-- end CSS-->
<script src="https://code.jquery.com/jquery-1.11.1.min.js"
        integrity="sha256-VAvG3sHdS5LqTT+5A/aeq/bZGa/Uj04xKxY8KM/w9EE=" crossorigin="anonymous"></script>
<script src="https://code.jquery.com/ui/1.11.4/jquery-ui.min.js"
        integrity="sha256-xNjb53/rY+WmG+4L6tTl9m6PpqknWZvRt0rO1SRnJzw=" crossorigin="anonymous"></script>
<title>Login | BioModels</title>
    <script type="text/javascript">
        $.appName = "biomodels";
        $.serverUrl = "https://www.biomodels.org";
        var helpHidden=1;
        
            var helpWidth=-1;
            var maxWidth=-1;
            var maxHelpWidth=800;
            var minHelpWidth=50;
            var stepWidth=30;
            var syncResize=0;
            function adjustWidth(newWidth) {
                if (syncResize==1) {
                    var delta= helpWidth - newWidth;
                    var mainWidth=$("#mainframe" ).width();
                    if (maxWidth==-1) {
                        maxWidth=mainWidth;
                    }
                    if (maxWidth<(mainWidth+delta)) {
                        mainWidth=maxWidth;
                    }
                    else {
                        mainWidth+=delta;
                    }
                    $( "#mainframe" ).width(mainWidth);
                    helpWidth=newWidth;
                }
            }
            function hideHelp() {
                $( "#helpPanel" ).removeClass("helpHeightWorkaround")
                adjustWidth(0);
                $( "#helpPanel" ).hide();
                helpHidden=1;
                helpWidth=-1;
                $('#toggleHelp').text("More about this page");
                $('#toggleHelp').attr("title", "Access help for this page");
            }
            function showHelp() {
                $( "#helpPanel" ).addClass("helpHeightWorkaround")
                helpWidth=-1;
                $("html, body").animate({ scrollTop: 0 }, "medium");
                $( "#helpPanel" ).width(800);
                    $( "#helpPanel" ).show();
                    adjustWidth(800);
                    $( "#helpPanel" ).position({
                        my: "right-1 bottom",
                        at: "right-1 bottom",
                        of: ".main-menu"
                    });
                    helpHidden=0;
                    $('#toggleHelp').text("Hide help");
                    $('#toggleHelp').attr("title", "Hide help");
                }
                var isDragged=false;
        
        $(function() {
        
        
            $("#helpPanel").resizable({
                        handles: 'n,e,s,w',
                        maxWidth: maxHelpWidth,
                        animate: true,
                        resize: function( event, ui ) {
                            if (helpWidth==-1) {
                                helpWidth=ui.originalSize.width;
                            }
                            adjustWidth(ui.size.width);
                        }
            });
            $( "#helpPanel").draggable({ cursor: "move",
                                          revert: false,
                                          contai
... (truncated for readability)
```

---

[← Small examples](https://bio.praison.ai/docs/examples/small.md) · [← All examples](https://bio.praison.ai/docs/examples.md)

## Related pages

- [07 — Compare two models](https://bio.praison.ai/docs/examples/small/compare-models.md)
- [03 — Trust scorecard](https://bio.praison.ai/docs/examples/small/trust-score.md)
- [05 — Simulate model](https://bio.praison.ai/docs/examples/small/simulate.md)
