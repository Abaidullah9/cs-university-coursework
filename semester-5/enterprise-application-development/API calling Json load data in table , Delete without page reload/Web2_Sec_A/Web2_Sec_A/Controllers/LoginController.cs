using Microsoft.AspNetCore.Mvc;
using Microsoft.Identity.Client;
using System.Reflection;
using Web2_Sec_A.Models;
namespace Web2_Sec_A.Controllers
{
    public class LoginController : Controller
    {

        public IActionResult Logout()
        {
            HttpContext.Session.Clear();
            return RedirectToAction("loginpage");
        }

        public IActionResult loginpage()
        {
            if (HttpContext.Session.GetString("uet") == null)
            {

                return View();
            }
            else
            {
                return RedirectToAction("dashboard");
            }




        }


        [HttpPost]
        public IActionResult check(string u, string p)
        {

            if (u == "danish" && p == "123")
            {
                HttpContext.Session.SetString("uet", u);

                return RedirectToAction("dashboard");
            }
            else
            {
                return RedirectToAction("loginpage");
            }




        }


        [HttpGet]
        public IActionResult dashboard()
        {
            //if (HttpContext.Session.GetString("uet") == null)
            //{
            //    return RedirectToAction("loginpage");
            //}
            //else
            //{
                List<TblEmp> emplst;


                using (SecAbContext mydb = new SecAbContext())
                {

                    emplst = mydb.TblEmps.Where(row => row.IntAge > 20).ToList();
                }


                return View(emplst);
            //}






        }
        [HttpGet]
        public int  addemp(string n, string a, string s)
        {
            int temp;
            using (SecAbContext mydb = new SecAbContext())
            {
                TblEmp myobj = new TblEmp { StrName=n, IntAge = Convert.ToInt32( a),FltSalary = Convert.ToDouble( s)};
                mydb.TblEmps.Add(myobj);
                temp = mydb.SaveChanges();
            }

            return temp;

        }

		[HttpPost]
		public IActionResult addEmp(string n, string a, string s)
		{
			int temp;
			using (SecAbContext mydb = new SecAbContext())
			{
				TblEmp myobj = new TblEmp { StrName = n, IntAge = Convert.ToInt32(a), FltSalary = Convert.ToDouble(s) };
				mydb.TblEmps.Add(myobj);
				temp = mydb.SaveChanges();
			}

            return RedirectToAction("dashboard");

		}


        [HttpGet]

        public IActionResult deleteemp(int pkid)
        {
            using (SecAbContext mydb = new SecAbContext())
            {
                TblEmp? temp = mydb.TblEmps.Where(x=>x.PkEmpid== pkid).FirstOrDefault();

                mydb.TblEmps.Remove(temp);
                mydb.SaveChanges();


            }
            return RedirectToAction("dashboard");
        }

        [HttpGet]
        public IActionResult editemp(int pkid) 
        {
            using (SecAbContext mydb = new SecAbContext())
            {
                HttpContext.Session.SetInt32("id", pkid);
                TblEmp? temp = mydb.TblEmps.Where(x => x.PkEmpid == pkid).FirstOrDefault();

                return View(temp);
            }

        }

        [HttpPost]
        public IActionResult edit(string pkid, string n, string a, string s)
        {
            using (SecAbContext mydb = new SecAbContext())
            {
                TblEmp? temp = mydb.TblEmps.Where(x => x.PkEmpid == HttpContext.Session.GetInt32("id")).FirstOrDefault();

                temp.StrName = n;
                temp.FltSalary = Convert.ToDouble(s);
                temp.IntAge = Convert.ToInt32(a);
                mydb.SaveChanges();

            }


            return RedirectToAction("dashboard");
        }



        [HttpDelete]

        public IActionResult delete_api(int pkid)
        {
            using (SecAbContext mydb = new SecAbContext())
            {
                TblEmp? temp = mydb.TblEmps.Where(x => x.PkEmpid == pkid).FirstOrDefault();

                mydb.TblEmps.Remove(temp);
                mydb.SaveChanges();


            }

            return Ok();
        }


        [HttpGet]
        public IActionResult get_our_data()
        {
            List<TblEmp> emplst;


            using (SecAbContext mydb = new SecAbContext())
            {

                emplst = mydb.TblEmps.ToList();

                return Json(emplst);


            }

        }

    }



}