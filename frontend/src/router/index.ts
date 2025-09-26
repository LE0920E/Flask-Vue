import { createRouter, createWebHistory } from 'vue-router'
import Home from '@/views/HomeView.vue'
import Login from '@/views/Login.vue'
import Search from '@/views/Search.vue'
import About from '@/views/NavigateBar/AboutView.vue'
import News from '@/views/NavigateBar/NewsView.vue'
import DefaultContent from '@/views/NavigateBar/DefultContentView.vue'
import Detail from '@/views/NavigateBar/DetailView.vue'
import Register from '@/views/Register.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'Home',
      component: Home,
      children:[
        {
          path:'/about',
          name:'About',
          component:About,
        },
        {
          path:'/news',
          name:'News',
          component:News,
          children:[
            {
              path:'details',
              name:'news_Details',
              component:Detail,
              props(route){
                console.log(route)
                return route.query
              }
            }
          ]
        },
        {
          path:'',
          name:'default',
          component:DefaultContent,
        }
      ]

    },
    {
      path: '/search/:searchText',
      name: 'Search',
      component: Search,
    },
    {
      path: '/login',
      name: 'Login',
      component: Login,
    },

    {
      path:'/register',
      name:'Register',
      component:Register,
    }
    
  ],
})

export default router
