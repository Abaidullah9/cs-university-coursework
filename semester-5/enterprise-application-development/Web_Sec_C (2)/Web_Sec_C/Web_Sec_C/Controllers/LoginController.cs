using Microsoft.AspNetCore.Mvc;
using Web_Sec_C.Models;

namespace Web_Sec_C.Controllers
{
    public class LoginController : Controller
    {

        [HttpGet]
        public IActionResult loginpage()
        {
            if(HttpContext.Session.GetString("username")==null)
            {

                return View();
            }
            else
            {
                return RedirectToAction("dashboard");
            }
        }

        [HttpPost]

        public IActionResult check(string uname, string upass)
        {
            if (uname=="danish" && upass=="123")
            {
                HttpContext.Session.SetString("username", uname);

                return RedirectToAction("dashboard");
            }
            else
            {
                return RedirectToAction("loginpage");
            }
        }


        public IActionResult dashboard()
        {
            if (HttpContext.Session.GetString("username")!=null)
            {
                List<TblPerson> mylist;


                using (SecBContext mydb = new SecBContext())
                {

                    mylist = mydb.TblPeople.Where(x => x.Age > 20).ToList();

                }



                return View(mylist);

            }
            else
            {
                return RedirectToAction("loginpage");
            }
          
        }

        [HttpPost]
        public IActionResult addperson(string n, string a, string s)
        {

            using (SecBContext mydb = new SecBContext())
            {
                TblPerson p = new TblPerson { Name = n, Age = Convert.ToInt32(a), Salary = Convert.ToInt32(s) };
                mydb.TblPeople.Add(p);
                mydb.SaveChanges();

            }
            return RedirectToAction("dashboard");
        }

        [HttpGet]
        public IActionResult logout()
        {
            HttpContext.Session.Clear();
            return RedirectToAction("loginpage");

        }


        [HttpGet]

        public IActionResult delete_person(int id)
        {
            using (SecBContext mydb = new SecBContext()) 
            {
                

                TblPerson? temp = mydb.TblPeople.Where(x=>x.PkId == id).FirstOrDefault();

                mydb.TblPeople.Remove(temp);
                mydb.SaveChanges(); 
            
            }

            return RedirectToAction("dashboard");
        }


        [HttpGet]
        public IActionResult editview(int id)
        {
            using(SecBContext mydb= new SecBContext())
            {
                HttpContext.Session.SetInt32("edit_key", id);
               TblPerson? temp = mydb.TblPeople.Where(x=>x.PkId==id).FirstOrDefault();
				return View(temp);
			}

           
        }

        [HttpPost]
        public IActionResult edit_person(string n, string a, string s)
        {

            int? id = HttpContext.Session.GetInt32("edit_key");

            using(SecBContext mydb = new SecBContext())
            {
                TblPerson? temp = mydb.TblPeople.Where(x => x.PkId == id).FirstOrDefault();
                if (temp != null)
                {
                    temp.Name = n;
                    temp.Age = Convert.ToInt32(a);
                    temp.Salary = Convert.ToInt32(s);

					mydb.SaveChanges();
				}

				return RedirectToAction("dashboard");
			}



        }

	}
}
