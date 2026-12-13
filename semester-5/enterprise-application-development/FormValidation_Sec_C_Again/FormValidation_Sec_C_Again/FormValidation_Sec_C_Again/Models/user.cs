using System.ComponentModel.DataAnnotations;

namespace FormValidation_Sec_C_Again.Models
{
    public class user
    {

        [Required(ErrorMessage ="Username is required")]
        [StringLength(10,MinimumLength =3, ErrorMessage ="Range should be in 3-10")]
        public string Uname {  get; set; }


        [Required(ErrorMessage = "Passowrd is required")]
        [DataType(DataType.Password)]
        public string Upass { get; set; }
    }
}
