# Schema cookbook (JSON-LD, copy-paste)

Rules: values must match visible content. No fake ratings, prices or FAQs.
Validate at search.google.com/test/rich-results before shipping.

## WebApplication (AI tool / SaaS)
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebApplication",
 "name":"BRAND","url":"https://example.ir/","inLanguage":"fa",
 "applicationCategory":"BusinessApplication","operatingSystem":"Web",
 "description":"ONE factual sentence with the head keyword.",
 "offers":{"@type":"Offer","price":"0","priceCurrency":"IRR",
           "description":"پلن رایگان + اشتراک ماهانه"}}
</script>
```

## FAQPage (only for FAQs visible on the page)
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
 {"@type":"Question","name":"آیا رایگان است؟",
  "acceptedAnswer":{"@type":"Answer","text":"بله، پلن رایگان روزانه دارد."}}]}
</script>
```

## Article (blog / guide)
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Article","headline":"TITLE",
 "inLanguage":"fa","datePublished":"2026-01-01","dateModified":"2026-01-01",
 "author":{"@type":"Person","name":"AUTHOR"},
 "publisher":{"@type":"Organization","name":"BRAND"}}
</script>
```

## Product + Offer (shop)
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Product","name":"PRODUCT",
 "offers":{"@type":"Offer","priceCurrency":"IRR","price":"990000",
 "availability":"https://schema.org/InStock","url":"https://example.ir/p/1"}}
</script>
```

## BreadcrumbList
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
 {"@type":"ListItem","position":1,"name":"خانه","item":"https://example.ir/"},
 {"@type":"ListItem","position":2,"name":"دسته","item":"https://example.ir/cat/"}]}
</script>
```

## Organization (brand entity, home page)
```html
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Organization","name":"BRAND",
 "url":"https://example.ir/","logo":"https://example.ir/logo.png",
 "sameAs":["https://t.me/CHANNEL","https://instagram.com/ACCOUNT"]}
</script>
```
