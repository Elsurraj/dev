  import './index.css';
import {useEffect} from 'react'; // 4.1k (gzipped: 1.8k)
import Aos from 'aos' //15k (gzipped: 4.8k)

import  './app.css'
import Header  from './component/Header/Header';
import Footer from './component/Footer/Footer';
import Hero from './component/Ul/Hero';
import Services from './component/Ul/Services';
import Skills from './component/Ul/Skills';
import Credentials from './component/Ul/Credentials';
import Portfolio from './component/Ul/Portfolio'
import Contact from './component/Ul/Contact';
import { ThemeProvider } from './context/ThemeContext';

function App(){
  useEffect(() =>{
    Aos.init();
  }, []);

  return(
  <ThemeProvider>
    <div className="transition-colors duration-300 min-h-screen bg-white dark:bg-gray-900">
      <Header />
      <main>
       <Hero />
       <Services />
       <Skills />
       <Credentials />
       <Portfolio />
       <Contact />
      </main>
      <Footer/>
    </div>
  </ThemeProvider>
)
}


export default App
