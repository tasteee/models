<script>
  import { onMount, tick } from 'svelte';
  import bundledCatalogUrl from '../catalog.json?url';
  import { metadataSearchText, modelSearchText, normalizeSearch } from './model-search.js';
  import { sortByDateAdded } from './model-dates.js';
  import PreviewMetadata from './PreviewMetadata.svelte';
  const customEndpoint=import.meta.env.VITE_CATALOG_URL;
  const endpoint=customEndpoint || 'https://raw.githubusercontent.com/tasteee/models/main/catalog.json';
  const STORE='tasteee.models.preferences.v1';
  const sizes=new Intl.NumberFormat(undefined,{maximumFractionDigits:2});
  const ints=new Intl.NumberFormat();
  const formats=[{label:'Name',value:'name'},{label:'Height',value:'height'},{label:'Triangle count',value:'triangles'},{label:'Date added',value:'dateAdded'}];
  const favorite='favorites', pageSizes=[5,20,50,100,250];
  let perPage=$state(50);
  let assets=$state([]), q=$state(''), selected=$state(null), order=$state(1), dateOrder=$state(-1), sort=$state('dateAdded'), active=$state('all'), page=$state(1), search=$state();
  let lists=$state([]), saved=$state({}), editing=$state(false), warmed=$state(false), listDialog=$state(null), draft=$state(''), draftDesc=$state(''), formError=$state(''), viewer=$state(), previewError=$state(''), previewLoaded=$state(false), failure=$state(''), loading=$state(true), ready=$state(false);
  const editStore=STORE+'.metadata.'+endpoint;
  let overrides=$state({});
  let metadata=$state(null), metadataError=$state('');
  const available=$derived([{id:favorite,name:'Favorites',description:''},...lists]);
  const activeList=$derived(available.find(e=>e.id===active));
  const matches=(row,id)=>saved[id]?.includes(row.id) ?? false;
  let category=$state(''), selectedTags=$state([]), tagsOpen=$state(false);
  const fields=a=>overrides[a.id]?.fields ?? a;
  const libraryTags=$derived([...new Set(assets.flatMap(asset=>fields(asset).tags??[])
    .filter(tag=>typeof tag==='string' && tag.trim()))].sort((a,b)=>a.localeCompare(b)));
  const listed=$derived(assets.filter(a=>active==='all'||matches(a,active)));
  const categories=$derived([...new Set(listed.map(a=>fields(a).category).filter(Boolean))].sort());
  const inCategory=$derived(listed.filter(a=>!category||fields(a).category===category));
  const tags=$derived([...new Set(inCategory.flatMap(a=>fields(a).tags??[]))].sort());
  const sources=[
    {id:'claude',tag:'claude',label:'Claude'},
    {id:'gpt',tag:'chatgpt',label:'GPT'},
    {id:'muse',tag:'muse',label:'Muse'},
  ];
  let sourceOff=$state([]);
  const sourceOf=a=>{const t=(fields(a).tags??[]).map(x=>String(x).toLowerCase());return sources.find(s=>t.includes(s.tag))?.id;};
  const toggleSource=id=>{sourceOff=sourceOff.includes(id)?sourceOff.filter(x=>x!==id):[...sourceOff,id];page=1;};
  function selectCategory(value){category=value;selectedTags=[];page=1;}
  function selectTag(value){
    selectedTags=selectedTags.includes(value) ? selectedTags.filter(tag=>tag!==value) : [...selectedTags,value];
    page=1;
  }
  const direction=$derived(sort==='dateAdded'?dateOrder:order);
  function selectSort(value){
    const next=value||'name';
    if(next==='dateAdded'&&sort!==next)dateOrder=-1;
    sort=next;
    page=1;
  }
  function flipSort(){
    if(sort==='dateAdded')dateOrder=-dateOrder;
    else order=-order;
    page=1;
  }
  const filtered=$derived.by(()=>{
    const tokens=normalizeSearch(q).split(' ').filter(Boolean);
    const results=inCategory.filter(a=>!sourceOff.includes(sourceOf(a)) && selectedTags.every(tag=>fields(a).tags?.includes(tag)) && tokens.every(t=>(overrides[a.id]?.searchText ?? a.searchText).includes(t)));
    if(sort==='dateAdded')return sortByDateAdded(results,dateOrder);
    return results.toSorted((a,b)=>{
      const delta=sort==='height'?(a.dimensions.height-b.dimensions.height):sort==='triangles'?((a.triangles||0)-(b.triangles||0)):a.name.localeCompare(b.name,undefined,{numeric:true});
      return order*(delta||a.name.localeCompare(b.name,undefined,{numeric:true}));
    });
  });
  const visible=$derived(filtered.slice((page-1)*perPage,page*perPage));
  const totalPages=$derived(Math.max(1,Math.ceil(filtered.length/perPage)));
  const fmt=(x)=>sizes.format(x);
  const dim=(a)=>[a.dimensions.width,a.dimensions.height,a.dimensions.depth].map(fmt).join(' × ')+' m';
  const get=(e)=>e.detail?.value ?? e.currentTarget?.value ?? '';
  $effect(()=>{
    if(ready){try{localStorage.setItem(STORE,JSON.stringify({lists,saved,perPage}));}catch{}}
  });
  onMount(()=>{
    try{ const s=JSON.parse(localStorage.getItem(STORE)||'{}');if(pageSizes.includes(s.perPage))perPage=s.perPage;lists=Array.isArray(s.lists)?s.lists:[];saved=s.saved&&typeof s.saved==='object'?s.saved:{}; }catch{}
    try{ overrides=JSON.parse(localStorage.getItem(editStore)||'{}') || {}; }catch{}
    ready=true;void load();
  });
  async function load(){
    loading=true; failure='';
    try{
      const res=await fetch(endpoint);
      if(!res.ok)throw Error('Catalog returned '+res.status);
      const doc=await res.json(), base=res.url || new URL(endpoint,location.href).href;
      if(!Array.isArray(doc.assets)) throw Error('Catalog format is invalid');
      const url=(p)=>new URL(p,base).href;
      const bundledSearch=!customEndpoint && doc.assets.some(a=>a.searchText==null || a.category==null)
        ? await loadBundledSearch() : new Map();
      const missing=doc.assets.filter(a=>(a.searchText==null || a.category==null) && !bundledSearch.has(a.id) && typeof a.metadata==='string');
      await loadMissingSearch(missing,url,bundledSearch);
      assets=doc.assets.map(a=>({
        ...a,
        category:a.category??bundledSearch.get(a.id)?.category,
        tags:a.tags??bundledSearch.get(a.id)?.tags,
        metadataUrl:a.metadata ? url(a.metadata) : (!customEndpoint ? url(a.model.replace(/\.glb$/i,'.metadata.json')) : null),
        model:url(a.model),
        thumbnail:url(a.thumbnail),
        searchText:modelSearchText({...a,searchText:a.searchText??bundledSearch.get(a.id)?.searchText}),
      }));
    }catch(err){ failure=err instanceof Error?err.message:'Catalog unavailable'; }
    finally{loading=false;}
  }
  async function loadBundledSearch(){
    try{
      const response=await fetch(bundledCatalogUrl);
      if(response.ok){
        const catalog=await response.json();
        return new Map(catalog.assets.map(a=>[a.id,a]));
      }
    }catch{}
    return new Map();
  }
  async function loadMissingSearch(rows,url,index){
    // Legacy catalogs can contain models newer than the bundled index.
    const batchSize=8;
    const signal=AbortSignal.timeout(5000);
    for(let start=0;start<rows.length&&!signal.aborted;start+=batchSize){
      await Promise.all(rows.slice(start,start+batchSize).map(async asset=>{
        try{
          const response=await fetch(url(asset.metadata),{signal});
          if(response.ok){
            const record=await response.json();
            index.set(asset.id,{category:record.category,tags:record.tags,searchText:metadataSearchText(record)});
          }
        }catch{}
      }));
    }
  }
  function choose(id){active=id;selectCategory('');}
  function toggle(asset,id){
    const set=new Set(saved[id]||[]);
    if(set.has(asset.id))set.delete(asset.id);else set.add(asset.id);
    saved={...saved,[id]:[...set]};
  }
  function showList(mode,asset=null){
    editing=false;listDialog={mode,asset,id:mode==='edit'?active:null};
    draft=mode==='edit'?activeList?.name||'':'';draftDesc=mode==='edit'?activeList?.description||'':'';formError='';
  }
  function saveList(){
    const name=draft.trim();if(!name)return;
    const id=listDialog.id||globalThis.crypto?.randomUUID?.()||('list-'+Date.now().toString(36)+Math.random().toString(36).slice(2,7));
    if(name.toLowerCase()==='all models'||available.some(l=>l.id!==id&&l.name.toLowerCase()===name.toLowerCase())){formError='That list name is already in use.';return;}
    if(listDialog.mode==='edit')lists=lists.map(l=>l.id===id?{...l,name,description:draftDesc.trim()}:l);
    else {lists=[...lists,{id,name,description:draftDesc.trim()}];if(listDialog.asset)toggle(listDialog.asset,id);else choose(id);}
    listDialog=null;
  }
  function deleteList(){
    const id=listDialog.id;lists=lists.filter(l=>l.id!==id);const next={...saved};delete next[id];saved=next;choose('all');listDialog=null;
  }
  async function readMetadata(asset){
    metadata=null; metadataError='';
    try{
      let record=asset;
      if(asset.metadataUrl){
        const response=await fetch(asset.metadataUrl);
        if(!response.ok)throw Error();
        record={...asset,...await response.json()};
      }
      if(selected?.id===asset.id)metadata={...record,...overrides[asset.id]?.fields};
    }catch{
      if(selected?.id===asset.id)metadataError='Couldn’t load model metadata.';
    }
  }
  function saveMetadata(fields){
    const updated={...metadata,...fields};
    const changes={...overrides,[selected.id]:{fields,searchText:modelSearchText({...updated,searchText:''})}};
    localStorage.setItem(editStore,JSON.stringify(changes));
    overrides=changes;
    metadata=updated;
  }
  async function searchTerm(term){
    selected=null; q=term; choose('all');
    await tick();
    search?.shadowRoot?.querySelector('input')?.focus();
  }
  async function preview(asset){
    selected=asset;void readMetadata(asset);previewLoaded=false;previewError='';
    try{ if(!warmed){await import('@google/model-viewer');warmed=true;} }
    catch{ if(selected?.id===asset.id)previewError='The 3D viewer could not load.'; }
  }
  async function focusSearch(e){
    if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k' || e.key==='/'&&!selected&&!listDialog&&!e.composedPath().some(t=>t instanceof HTMLElement&&/^(INPUT|TEXTAREA|Z-INPUT)$/.test(t.tagName))){
      e.preventDefault();choose('all');await tick();search?.shadowRoot?.querySelector('input')?.focus();
    }
  }
</script>
<svelte:window onkeydown={focusSearch}/>
<header class="top"><div class="shell masthead"><a class="mark" href="./" aria-label="Models home"><span aria-hidden="true">◇</span> Models</a><a href="https://github.com/tasteee/models" class="repo">GitHub ↗</a></div></header>
<main class="shell">
  <div class="hero">
    <p>Search, organize into lists, and inspect your models in 3D.</p>
    <search class="search">
      <z-input bind:this={search} label="Search all models" type="search" placeholder="Search by name, category, or keyword…" value={q} oninput={(e)=>{q=get(e);if(q)active='all';page=1;}}>
        <span slot="prefix" aria-hidden="true">⌕</span>
        {#if q}<z-button slot="suffix" kind="plain" size="xs" aria-label="Clear search" onclick={()=>{q='';page=1;}}>×</z-button>{:else}<z-kbd slot="suffix" size="xs">/</z-kbd>{/if}
      </z-input>
    </search>
  </div>
  <section aria-label="Model library">
    <div class="listbar">
      <div role="group" aria-label="Filter by list" class="chips">
        <z-button kind={active==='all'?'soft':'outline'} tone={active==='all'?'primary':'neutral'} size="sm" aria-pressed={active==='all'} onclick={()=>choose('all')}>All models <span class="count">{assets.length}</span></z-button>
        {#each available as list (list.id)}
          <z-button kind={active===list.id?'soft':'outline'} tone={active===list.id?'primary':'neutral'} size="sm" aria-pressed={active===list.id} onclick={()=>choose(list.id)}>{list.id===favorite?'♡ ':''}{list.name} <span class="count">{assets.filter(a=>matches(a,list.id)).length}</span></z-button>
        {/each}
      </div>
      <z-button kind="solid" tone="primary" size="sm" onclick={()=>showList('new')}>＋ New list</z-button>
    </div>
    {#if activeList && activeList.id!==favorite}
      <div class="listdesc"><span>{activeList.description || 'No list description'}</span><z-button size="sm" kind="outline" onclick={()=>showList('edit')}>Edit list</z-button></div>
    {/if}
    {#if categories.length || category}
      <div class="facets">
        <div class="term-list" role="group" aria-label="Filter by category">
          <button aria-pressed={!category} onclick={()=>selectCategory('')}>All categories</button>
          {#each categories as value}<button aria-pressed={category===value} onclick={()=>selectCategory(value)}>{value}</button>{/each}
        </div>
        {#if tags.length || selectedTags.length}
          <button class="tags-toggle" aria-expanded={tagsOpen} onclick={()=>tagsOpen=!tagsOpen}>{tagsOpen?'Hide tags':'Browse tags'} {tagsOpen?'▴':'▾'}</button>
          {#if !tagsOpen}
            {#each selectedTags as tag (tag)}<button class="clear-tag" aria-label={'Remove tag '+tag} onclick={()=>selectTag(tag)}>{tag} ×</button>{/each}
          {/if}
          {#if tagsOpen}<div class="term-list tag-cloud" role="group" aria-label="Filter by tag">
            {#each tags as value (value)}<button aria-pressed={selectedTags.includes(value)} onclick={()=>selectTag(value)}>{value}</button>{/each}
          </div>{/if}
        {/if}
      </div>
    {/if}
    <div class="sources" role="group" aria-label="Filter by generator">
      {#each sources as src (src.id)}
        <button type="button" class="source source-{src.id}" aria-pressed={!sourceOff.includes(src.id)} onclick={()=>toggleSource(src.id)}>
          <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="currentColor">
            {#if src.id==='claude'}<path d="M12 2l1.6 6.2L19 4.6l-3.4 5.4 6.4 1.2-6.4 1.2 3.4 5.4-5.4-3.6L12 22l-1.6-6.2L5 19.4l3.4-5.4L2 12.8l6.4-1.2L5 6.2l5.4 3.6z"/>
            {:else if src.id==='gpt'}<path d="M12 2.5a4.6 4.6 0 0 1 4 2.3 4.6 4.6 0 0 1 3.8 6.9 4.6 4.6 0 0 1-2.3 8 4.6 4.6 0 0 1-8 1.5 4.6 4.6 0 0 1-5.3-6.7 4.6 4.6 0 0 1 3-7.3A4.6 4.6 0 0 1 12 2.5zm0 3.2l-4.6 2.7v5.2l4.6 2.7 4.6-2.7V8.4z" fill-rule="evenodd"/>
            {:else}<path d="M3 19V5h3.2L12 13l5.8-8H21v14h-3V10.4l-6 8.2-6-8.2V19z"/>{/if}
          </svg>{src.label}
        </button>
      {/each}
    </div>
    <div class="subbar">
      <p role="status">{loading?'Loading models…':filtered.length===assets.length?assets.length+' models':filtered.length+' of '+assets.length+' models'}</p>
      <div class="sort">
        <label class="page-size">Per page
          <select value={perPage} onchange={(event)=>{perPage=Number(event.currentTarget.value);page=1;}}>
            {#each pageSizes as size}<option value={size}>{size}</option>{/each}
          </select>
        </label>
        <z-select aria-label="Sort models" size="sm" kind="outline" options={formats} value={sort} onchange={(e)=>selectSort(get(e))}></z-select>
        <z-button kind="outline" size="sm" aria-label={direction===1?'Sort descending':'Sort ascending'} onclick={flipSort}>{direction===1?'↑':'↓'}</z-button>
      </div>
    </div>
    {#if loading}<div class="empty"><z-spinner></z-spinner></div>
    {:else if failure}<div class="empty"><z-empty-state heading="Couldn’t open the model catalog" description={failure}><z-button onclick={load}>Try again</z-button></z-empty-state></div>
    {:else if !visible.length}<div class="empty"><z-empty-state heading={q||category||selectedTags.length?'No models match your search':active==='all'?'No models yet':'This list is empty'} description={q||category||selectedTags.length?'Try another search term or clear a filter.':'Open a model to add it to a list.'}></z-empty-state></div>
    {:else}
      <div class="grid" aria-label="Models">
        {#each visible as model (model.id)}
          <z-card kind="filled" class="card">
            <div class="thumbwrap">
              <button class="thumb" aria-label={'Open 3D preview for '+model.name} onclick={()=>preview(model)}><img src={model.thumbnail} alt="" loading="lazy" decoding="async" width="512" height="512"/></button>
              <z-button class="favorite" size="sm" kind="solid" tone={matches(model,favorite)?'danger':'neutral'} is-icon aria-pressed={matches(model,favorite)} aria-label={(matches(model,favorite)?'Remove ':'Favorite ')+model.name} onclick={()=>toggle(model,favorite)}>{matches(model,favorite)?'♥':'♡'}</z-button>
              <z-badge class="measures" size="sm" kind="soft">{dim(model)}</z-badge>
            </div>
            <div class="cardbody">
              <h2><button class="title" onclick={()=>preview(model)}>{model.name}</button></h2>
              <z-button size="sm" kind="plain" is-icon aria-label={'Add '+model.name+' to a list'} onclick={()=>showList('assign',model)}>⋯</z-button>
              <div class="tags">{#each lists.filter(l=>matches(model,l.id)) as list (list.id)}<z-badge size="xs" kind="soft">{list.name}</z-badge>{/each}</div>
            </div>
          </z-card>
        {/each}
      </div>
      {#if totalPages>1}<nav class="pagination" aria-label="Model pages"><z-button kind="outline" is-disabled={page===1} onclick={()=>page--}>Previous</z-button><span>{page} / {totalPages}</span><z-button kind="outline" is-disabled={page===totalPages} onclick={()=>page++}>Next</z-button></nav>{/if}
    {/if}
  </section>
</main>
{#if selected}
  <z-dialog is-open size="xl" heading={selected.name} class="preview" onclose={()=>selected=null}>
    <div class="previewbody">
      <div class="viewstage">
        {#if warmed && !previewError}
          <model-viewer bind:this={viewer} src={selected.model} poster={selected.thumbnail} alt={selected.name+' interactive 3D model'} camera-controls touch-action="pan-y" exposure="1.1" shadow-intensity="0.5" camera-orbit="35deg 73deg auto" onload={()=>previewLoaded=true} onerror={()=>previewError='The GLB could not be displayed.'}></model-viewer>
          {#if !previewLoaded}<div class="viewstatus"><z-spinner></z-spinner><span>Loading 3D model…</span></div>{/if}
        {:else}
          <img src={selected.thumbnail} alt={selected.name}/>
          <div class="viewstatus">{#if !previewError}<z-spinner></z-spinner>{/if}<span>{previewError||'Loading 3D viewer…'}</span></div>
        {/if}
        <div class="canvas-info">
          <a href={selected.model} target="_blank" rel="noreferrer" aria-label="Open GLB in a new tab">Open GLB ↗</a>
          <div class="canvas-stats">
            {#if selected.triangles != null}<span>{ints.format(selected.triangles)} triangles</span>{/if}
            <span aria-label={'Dimensions '+dim(selected)}>{dim(selected)}</span>
          </div>
        </div>
      </div>
      <aside aria-label="Model details" class="details">
        {#if metadata}
          {#key selected.id}<PreviewMetadata record={metadata} tagSuggestions={libraryTags} onsave={saveMetadata} onsearch={searchTerm}/>{/key}
        {:else if metadataError}
          <p role="status">{metadataError}</p><button onclick={()=>readMetadata(selected)}>Retry</button>
        {:else}<p role="status">Loading metadata…</p>{/if}
        <h3>Lists</h3>
        {#each available as list (list.id)}
          <z-button size="sm" kind={matches(selected,list.id)?'soft':'outline'} aria-pressed={matches(selected,list.id)} onclick={()=>toggle(selected,list.id)}>{matches(selected,list.id)?'✓ ':''}{list.name}</z-button>
        {/each}
        <z-button size="sm" kind="plain" onclick={()=>showList('new',selected)}>＋ New list</z-button>
      </aside>
    </div>
    <z-button slot="footer" kind="outline" onclick={()=>{if(viewer){viewer.cameraOrbit='35deg 73deg auto';viewer.cameraTarget='auto auto auto';viewer.jumpCameraToGoal?.();}}}>Reset view</z-button>
    <z-button slot="footer" kind="solid" onclick={()=>selected=null}>Close</z-button>
  </z-dialog>
{/if}
{#if listDialog}
  <z-dialog is-open heading={listDialog.mode==='edit'?'Edit list':listDialog.mode==='assign'?'Add to lists':'New list'} onclose={()=>listDialog=null}>
    <div class="listedit">
      {#if listDialog.mode==='assign'}
        <p>{listDialog.asset.name}</p>
        {#each available as list (list.id)}<z-button size="sm" kind={matches(listDialog.asset,list.id)?'soft':'outline'} aria-pressed={matches(listDialog.asset,list.id)} onclick={()=>toggle(listDialog.asset,list.id)}>{matches(listDialog.asset,list.id)?'✓ ':''}{list.name}</z-button>{/each}
        <z-button size="sm" kind="plain" onclick={()=>showList('new',listDialog.asset)}>＋ New list</z-button>
      {:else}
        <z-input label="List name" placeholder="List name" value={draft} oninput={(e)=>{draft=get(e);formError='';}} onkeydown={(e)=>{if(e.key==='Enter')saveList();}}></z-input>
        <z-input label="Description (optional)" placeholder="Description (optional)" value={draftDesc} oninput={(e)=>draftDesc=get(e)}></z-input>
        {#if formError}<p role="alert">{formError}</p>{/if}
        {#if listDialog.mode==='edit'}
          {#if editing}<p>This removes the list, not its models.</p><z-button size="sm" tone="danger" kind="outline" onclick={()=>{deleteList();editing=false;}}>Confirm delete list</z-button>
          {:else}<z-button size="sm" tone="danger" kind="plain" onclick={()=>editing=true}>Delete list</z-button>{/if}
        {/if}
      {/if}
    </div>
    <z-button slot="footer" kind="outline" onclick={()=>{listDialog=null;editing=false;}}>{listDialog.mode==='assign'?'Done':'Cancel'}</z-button>
    {#if listDialog.mode!=='assign'}<z-button slot="footer" kind="solid" tone="primary" is-disabled={!draft.trim()} onclick={saveList}>{listDialog.mode==='edit'?'Save':'Create list'}</z-button>{/if}
  </z-dialog>
{/if}
