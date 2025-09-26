const Util={
    searchAPI(router,searchText){
        if (searchText.value.trim()) {
            router.push(`/search/${searchText.value.trim()}`)
        }
        else{
            router.push(`/`)
        }
    }
}

export default Util;