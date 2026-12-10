<script>
  import { dateAddedDetails } from './model-dates.js';
  let {record, tagSuggestions, onsave, onsearch}=$props();
  const dateAdded=$derived(dateAddedDetails(record));
  const groups=[['category','Category'],['subcategories','Subcategories'],['tags','Tags'],['aliases','Aliases']];
  let draft=$state(null), error=$state('');
  let tagInput, aliasInput;
  function terms(key){
    const value=record[key];
    return Array.isArray(value)?value:value?[value]:[];
  }
  function edit(){
    draft={
      description:record.description??'',
      category:terms('category').join(', '),
      subcategories:terms('subcategories').join(', '),
      tags:[...terms('tags')],
      aliases:[...terms('aliases')],
    };
    error='';
  }
  function editedTerms(key,input){
    // Keep chips from reflowing the form on blur, then include any draft on Save.
    const text=input?.shadowRoot?.querySelector('[part=control]')?.value??'';
    const pending=text.split(/[,\r\n]+/).map(term=>term.trim()).filter(Boolean);
    return [...new Set([...draft[key],...pending])];
  }
  function save(event){
    event.preventDefault();
    const fields={
      description:draft.description.trim(),
      category:draft.category.trim(),
      subcategories:[...new Set(draft.subcategories.split(',').map(term=>term.trim()).filter(Boolean))],
      tags:editedTerms('tags',tagInput),
      aliases:editedTerms('aliases',aliasInput),
    };
    try{onsave(fields);draft=null;}catch{error='Couldn’t save these edits in this browser.';}
  }
</script>
<section class="metadata-panel">
  <div class="metadata-heading"><h3>Model details</h3>
    {#if !draft}<button class="edit-link" onclick={edit}>Edit metadata</button>{/if}
  </div>
  {#if draft}
    <form onsubmit={save}>
      <label>Description<textarea rows="3" bind:value={draft.description}></textarea></label>
      <label>Category<input bind:value={draft.category} /></label>
      <label>Subcategories<input bind:value={draft.subcategories} /></label>
      <label for="metadata-tags">Tags
        <z-tag-input id="metadata-tags" bind:this={tagInput} aria-label="Tags" size="sm" delimiter="," is-draft-kept-on-blur
          value={draft.tags}
          suggestions={tagSuggestions} placeholder="Find or add a tag"
          onchange={(event)=>{draft.tags=event.detail.value;}}></z-tag-input>
      </label>
      <label for="metadata-aliases">Aliases
        <z-tag-input id="metadata-aliases" bind:this={aliasInput} aria-label="Aliases" size="sm" delimiter="," is-draft-kept-on-blur
          value={draft.aliases}
          placeholder="Add an alternate name"
          onchange={(event)=>{draft.aliases=event.detail.value;}}></z-tag-input>
      </label>
      <small>Use comma or Enter to add a tag or alias. Tag suggestions come from the library.</small>
      <small>Separate subcategories with commas. Edits are saved in this browser.</small>
      {#if error}<p role="alert">{error}</p>{/if}
      <div><button type="submit">Save changes</button> <button type="button" onclick={()=>draft=null}>Cancel</button></div>
    </form>
  {:else}
    {#if record.description}<p>{record.description}</p>{/if}
    {#if dateAdded}
      <div class="term-group"><h4>Date added</h4><time datetime={dateAdded.iso}>{dateAdded.label}</time></div>
    {/if}
    {#each groups as [key,label]}
      {#if terms(key).length}
        <div class="term-group"><h4>{label}</h4><div class="term-list">
          {#each terms(key) as term}<button title={'Search for '+term} onclick={()=>onsearch(term)}>{term}</button>{/each}
        </div></div>
      {/if}
    {/each}
  {/if}
</section>
