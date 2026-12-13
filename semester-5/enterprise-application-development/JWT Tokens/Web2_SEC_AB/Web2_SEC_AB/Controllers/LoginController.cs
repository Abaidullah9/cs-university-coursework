using Microsoft.AspNetCore.DataProtection;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore.Query.Internal;
using Microsoft.Identity.Client;
using Web2_SEC_AB.Models;
using Microsoft.IdentityModel.Tokens;
using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Text;
using Microsoft.AspNetCore.Authorization;
namespace Web2_SEC_AB.Controllers
{
    public class LoginController : Controller
    {
        private readonly IConfiguration _config;

        public LoginController(IConfiguration config)
        {
            _config = config;
        }

        public IActionResult mypractice()
        {
            return View();
        }


        public IActionResult loginpage()
        {
            
                return View();
          
        }

        [Authorize(AuthenticationSchemes = "JwtAuth")]
        public IActionResult dashboard()
        {

            
                List<TblPerson> mylist;

                using (SecBContext mydb = new SecBContext())
                {

                    mylist = mydb.TblPeople.ToList();

                }


                return View(mylist);

            

        }
        [Authorize(AuthenticationSchemes = "JwtAuth")]
        [HttpPost]
        public IActionResult addperson(string n, string a, string s)
        {

            using (SecBContext db = new SecBContext()) 
            {
                TblPerson p = new TblPerson { Name = n, Age = Convert.ToInt32( a), Salary = Convert.ToInt32(s) };
                db.TblPeople.Add(p);
                db.SaveChanges();
            
            }

            return RedirectToAction("dashboard");
        }

        private string GenerateJwtToken(string username)
        {
            var jwt = _config.GetSection("Jwt");
            var key = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwt["Key"]));

            var creds = new SigningCredentials(key, SecurityAlgorithms.HmacSha256);

            var claims = new[]
            {
            new Claim(ClaimTypes.Name, username)
        };

            var token = new JwtSecurityToken(
                issuer: jwt["Issuer"],
                audience: jwt["Audience"],
                claims: claims,
                expires: DateTime.UtcNow.AddMinutes(Convert.ToDouble(jwt["ExpireMinutes"])),
                signingCredentials: creds
            );

            return new JwtSecurityTokenHandler().WriteToken(token);
        }

        [HttpPost]
        public IActionResult check(string u, string p)
        {
            if(u=="danish" && p=="123")
            {
                var token = GenerateJwtToken(u);

                // Save JWT Token in HttpOnly Cookie
                Response.Cookies.Append("jwtToken", token, new CookieOptions
                {
                    HttpOnly = true,
                    //Secure = true, // only on https
                    Expires = DateTime.UtcNow.AddMinutes(60)
                });
                return RedirectToAction("dashboard");
            }
            else
            {
                return RedirectToAction("loginpage");
            }
        }

        [Authorize(AuthenticationSchemes = "JwtAuth")]
        [HttpGet]
        public IActionResult delete_person(int id)
        {

            using (SecBContext mydb = new SecBContext())
            {
               

                TblPerson? temp = mydb.TblPeople.Where(x=>x.PkId==id).FirstOrDefault();

                mydb.TblPeople.Remove(temp);

                mydb.SaveChanges();


            }

                return RedirectToAction("dashboard");
        }

        [HttpGet]
        public IActionResult edit_page(int id)
        {
            using (SecBContext mydb = new SecBContext())
            {
                var temp = mydb.TblPeople.Where(x => x.PkId == id).FirstOrDefault();
                HttpContext.Session.SetInt32("edit_id", id);
                
                return View(temp);

            }
            
        }

        [HttpPost]
        public IActionResult editperson(string n, string a, string s)
        {
            try
            {
                using (SecBContext mydb = new SecBContext())
                {
                    if (HttpContext.Session.GetInt32("edit_id") != null)
                    {
                        TblPerson? temp = mydb.TblPeople.Where(x => x.PkId == HttpContext.Session.GetInt32("edit_id")).FirstOrDefault(); ;
                        if (temp != null)
                        {
                            temp.Name = n;
                            temp.Age = Convert.ToInt32(a);
                            temp.Salary = Convert.ToInt32(s);
                            mydb.SaveChanges();
                        }

                    }


                }
                return RedirectToAction("dashboard");

            }
            catch {

                return RedirectToAction("error");
            
            }
            

                
        }

        [HttpDelete]
        public IActionResult deleteAPI(int id)
        {

            using (SecBContext mydb = new SecBContext())
            {


                TblPerson? temp = mydb.TblPeople.Where(x => x.PkId == id).FirstOrDefault();

                mydb.TblPeople.Remove(temp);

                mydb.SaveChanges();


            }

            return Ok();
        }


        [HttpGet]
        public IActionResult Error()
        {
            return View();
        }

        public IActionResult Logout()
        {
            Response.Cookies.Delete("jwtToken");
            return RedirectToAction("Loginpage");
        }



    }


}
